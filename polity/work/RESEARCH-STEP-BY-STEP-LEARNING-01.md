# Research: the step-by-step layer

**Date:** 9 November 2026
**Branch:** `arena/fee670f7-mp`, tip `ddaa101`
**Question asked:** from the position of a new aspirant who knows nothing, how does this book
actually teach, is it the video-lecture model, and what should Implementor 1 add so that a reader
learns in steps rather than reads a reference?
**Answer in one line:** the content is stronger than the teaching. The book is a well-made
reference with an examination layer and a Madhya Pradesh layer on every chapter, and it is missing
the three things that make a course work: a sequence, a unit of one idea, and a check. That is
additive work, not a rewrite, and it removes no fact.

---

## 0. What I checked first

**Auditor 1 has not moved.** `origin/arena/edcf8c4f-mp` is still at `9f8e55c`, "docs: add external
Economics and English research packet", dated **7 November**. That is the same tip as two turns ago
and the same commit I verified before: the five part Economics and English packet, 270 lines, dash
clean. Its predecessors are `89174e4` (audit of Implementor `241f70e`), `b0813a1` (Display 12
handoff), `9ffc1eb` (four-batch publication blockers), `581d1c2` (D-5 readiness), `bde1725`,
`e386e99` and `f3c022e` (architect rulings). No new Auditor 1 research exists to read.

**The work has moved elsewhere.** `origin/main` is at `2f0c069` on **12 November**, two commits
ahead of what I read last turn: `f760059` completes Medieval India H09 to H15, and `2f0c069` adds
the master SVGs for the Gupta and Maratha offices. The Modern India directive is new on `main` and
it is the most useful document I found this turn, because it names the pedagogy the whole project
was supposed to use.

**The invariant that already exists.** `book/MASTER-MULTI-AGENT-EXHAUSTIVE-BLUEPRINT-1000LOC.md`
section 0.4, and the same line repeated in sections 7.1 to 7.4 and in every agent directive:

> **Phase 1: Trigger** (the crisis, catalyst, market imbalance, or historical event that
> necessitated change)
> **Phase 2: Mechanism** (the exact statutory section, seat formula, institutional rule, or
> technical procedure)
> **Phase 3: Outcome** (the formal constitutional resolution, treaty signing, macroeconomic
> result, or structural effect)
> **Phase 4: Exam Trap** (nuances, jurisdictional exceptions, dating debates and answer-writing
> pitfalls)

So the step-by-step model is not something we need to invent. It is written into the specification
and it has not been applied to Polity. That is the finding.

---

## 1. The aspirant test: what a zero-knowledge reader actually meets

I opened the book as a reader would, `polity/book/index.html` first, then `01a`.

**The contents page is a list, not a course.** It names eight parts and 42 pages with one line
each, all marked "available". Nothing says where to begin, how long a page takes, what to know
before it, or what to do when it is finished. An aspirant who has never read Laxmikanth has no way
to know that `01c` is 53,509 words, that `01a` and `01b` are the ramp into it, or that `04` is a
mains answer and not a chapter.

**The first page is good prose and no on-ramp.** `01a` opens:

> Chapter 1 · Part 1. A Licence Becomes a Power. 1600 to 1757. The Company arrives with a charter
> and a warehouse, and leaves this part holding a victory in a mango grove and no title of an
> empire.
> What this part settles. What the charter of 1600 granted and what it withheld; how a trading
> factory became a fortified town; why the farman of 1717 was read two ways.
> 1.1 How the British arrived, 1600 to 1757. Before there is a statute there is a charter, and
> before there is a government in Calcutta there is a warehouse with a wall around it.

That is a strong opening. It states a question and answers it in the first sentence. What it does
not do is tell a beginner what a charter is, why a charter of an English queen bound an Indian
emperor's subjects, or why any of this is in a Polity book rather than a History one. The book
assumes a reader who knows the map it is drawing on.

**Chapter 1 is 70,000 words before any constitutional article appears.** `01a` 2,975, `01b` 12,529,
`01c` 53,509. A beginner's reasonable response is to start at chapter 5 or 8, where the articles
are, and then fail the mains question that asks why the fundamental rights chapter looks the way it
does.

**There is no retrieval practice anywhere.** Not one page has a recall block, a self test, or an
answer to check against. `28d-prelims-mocks` holds a withheld key, which is correct, and it is the
only practice surface in 42 pages. Reading without retrieval is the single largest known deficit in
self-study, and it is the one thing a book can fix cheaply.

---

## 2. What the book already does well, measured

I measured all 42 source pages rather than trusting the audit dashboard, which reads a retired tree
and reports zeroes (see the note at the end).

**Every chapter has a repeating spine.** Parsed from `data-group`, the parts of each chapter run
in the same order: a design or map part, a mechanism part, a record part, then **`Part · The
examination`** and almost always **`Part · Madhya Pradesh and the present`**. Thirty six of 42
pages carry an examination part. That structure is exactly what a course needs; it is only missing
the connective tissue between chapters.

**The examination layer is real, not decorative.** 40 current affairs blocks with seventeen fields
each and a live review date; 30 keyed answers and 12 mains items that the keys gate cross-checks;
`29c` holds four full model answers and `29d` the State lab; `28c` the MPPSC prelims method.

**The prose is causal.** The median page carries 2.8 explicit causal connectives per thousand words
("because", "therefore", "in response", "which is why") and 1.4 demand verbs per thousand. `01c`,
the heaviest page, has 111 and 178. The reasoning is on the page, which is why the book reads well
and why the fix is packaging rather than writing.

**The committees are already tabulated.** `02` has a table naming each Assembly committee, its
chairman and what it produced, including that Nehru chaired the Union Powers, Union Constitution and
States Committees and that Ambedkar's drafting work is separate. That is the raw material for the
chain I propose below.

---

## 3. The five gaps, each measurable

| Gap | Measured | Why it hurts a beginner |
|---|---|---|
| No sequence | 42 pages, no reading order beyond a contents list | no way to know what is prerequisite |
| No unit of one idea | 440 stations, median page 5,000 words, `01c` at 53,509 | nothing to finish in a sitting, nothing to tick off |
| No retrieval | 0 recall blocks in 42 pages | reading without testing does not stick |
| No chain from demand to artifact | demand verbs present, the six step chain never schematised | the mains answer needs the chain, not the facts |
| No historiography | every page states outcomes, none states whose account it follows | "what each leader wanted and what landed" is exactly the question that separates a 60 from a 90 |

The last one is the user's own question and the least served. A page can say "the Assembly adopted
the Objectives Resolution" and be correct and still leave a candidate unable to answer *why Nehru
wanted a resolution before a constitution, what he gave up to get it, and what the Drafting
Committee then did to his words*. That is a different kind of statement from a fact, and the book
does not make it.

---

## 4. Is this the video-lecture model?

**I did not open the link.** YouTube is on the standing banned list for this project, and a video
cannot be a citation for a constitutional fact in any case. What follows compares to the **form**
of that genre, which is described in the question itself: animated, sequential, story first, exam
linked. It is not a judgement of any particular channel.

**Where we are the same.** Story before definition: `01a` opens on a warehouse with a wall around
it, not on a definition of sovereignty. Why before what: every part opens with "What this part
settles". Exam at the end: every chapter has an examination part. Sequence of events: `01c` runs
1858, 1861, 1892, 1909, 1919, 1935, 1942, 1947 in order.

**Where we differ, and should.** A lecture is one hour and must simplify; a book is permanent and
can carry the section number, the proviso, the exception. The whole point of this project is that
the video model loses the nuance the exam tests. We should not adopt its compression.

**Where we are worse.** A playlist has an order, a unit that ends, and a reason to come back
tomorrow. We have none of those. And a video makes you answer questions in the last two minutes;
we never ask.

**Verdict.** Same instinct, different instrument, and the instrument is currently missing its
course layer. The thing to borrow is **sequence, one idea per unit, and a check**. The thing not to
borrow is the cutting of the fact base, which the ruling of 8 November already forbids.

---

## 5. The unit I propose: the chain

Keep every station. Add one small structured object above the stations of a historical or
institutional chapter, and one at the end. Call it a **chain**, six fields, in this order:

| Field | Question it answers | Where the answer comes from |
|---|---|---|
| **Demand** | what was asked for, in whose words | petition, resolution, speech, CAD |
| **Actor** | who asked, and who refused | named person, party, association |
| **Forum** | where the demand was made and who had the power to grant it | Assembly, Round Table, Parliament, Court |
| **Instrument** | the exact text that answered it | section, article, proviso, clause |
| **Outcome** | what actually changed, and for whom | the statute in operation, the case, the number |
| **Gap** | what was asked for and not granted, and where it went next | the next demand, or the amendment that came later |

The sixth field is the one no textbook has and the exam rewards, because it is what turns a list of
dates into an argument. A chain that ends "and the demand was granted" is a summary; a chain that
ends "and here is the half that was refused, and here is the year it came back" is an answer.

The chain sits above the stations and changes none of them. It is a map of the chapter, in six
lines, and the stations are the territory already written.

**Overlay with the four phase invariant**, so the project keeps one vocabulary rather than two:
Trigger is the Demand and the Actor, Mechanism is the Forum and the Instrument, Outcome is the
Outcome, Exam Trap is the Gap plus the existing examination part.

**Retrieval, in the same object.** Six questions with the answers one scroll below, drawn from the
chain and the chapter's own keyed answers. No new facts, so the keys gate still audits them.

---

## 6. Two worked chains, one of them fully sourced this session

**Chain A, Article 3 and the 2023 judgment.** This one is complete and every line is from a source
opened in this session.

- **Demand**: that a State cannot be converted into a Union Territory without its consent and
  without an amendment. Raised by the petitioners challenging the 2019 reorganisation.
- **Actor**: the petitioners before the Constitution Bench; the Union defended through the
  Solicitor General.
- **Forum**: the Supreme Court, five judges, judgment of 11 December 2023, `2023 INSC 1058`.
- **Instrument**: Article 3 with its first proviso and Explanation I, and sections 3 and 4 of the
  Jammu and Kashmir Reorganisation Act 2019.
- **Outcome**: section 3 upheld. The Court held the first proviso requires views and not consent,
  and that views could not be taken while the State was under President's rule and Parliament was
  exercising the legislature's functions. Section 4 was not decided.
- **Gap**: whether Article 3 permits Parliament to extinguish statehood was **left open**, on the
  Solicitor General's assurance that statehood would be restored after elections. The demand that
  failed, and the door it left ajar, in one line.

That chain is now on `07-union-and-territories.html` as prose after the patch of last turn. Turning
it into the six line object is a formatting job, not a research job.

**Chain B, the schedule areas and PESA.** Also complete, also from sources opened this session.

- **Demand**: that Part IX should not be imposed uniformly on tribal areas, and that tribal custom
  should govern.
- **Actor**: Parliament, acting on the constitutional bridge; the State legislatures bound by it.
- **Forum**: Parliament, under Article 243M(4)(b).
- **Instrument**: PESA 1996, section 3 extending Part IX, section 4 setting the standard, and in
  Madhya Pradesh the State PESA Rules of 15 November 2022.
- **Outcome**: gram sabhas empowered over natural resources; customary law made the test of a
  State's panchayat law.
- **Gap**: the Act sets a standard and leaves the enforcement to State rules, which is why the
  same Act produced ten different State regimes and a 2022 notification in one of them, twenty six
  years later.

**Chain C, the one I could not source and am not writing.** The Objectives Resolution chain is the
best teaching example in the whole book and I do not have it: Nehru moves the resolution on
13 December 1946, the Assembly adopts it on 22 January 1947, the Drafting Committee changes
"Independent Sovereign Republic" to "Sovereign Democratic Republic" and adds "Fraternity", and the
Forty Second Amendment inserts "Socialist" and "Secular" in 1976. The last two steps in that
sequence are exactly "what they asked for, what they got, and what landed later", and the book's
`02` and `05` between them have the material but not the comparison.

Every secondary account I could open repeats the sequence; none of them is a source. The primary is
the Constituent Assembly Debates, Volume I of 13 December 1946 and Volume II of 22 January 1947,
and the Drafting Committee's note. CAD India (`cadindia.clpr.org.in`) returns HTTP 500 from this
sandbox and the Parliament library is not reachable. **This is the single highest value fetch left
in the project**: two volumes of the Debates unlock the chain for the Preamble, the Objectives
Resolution, the Cabinet Mission and the three readings, which is four chapters of teaching from one
source.

---

## 7. The source ladder, and what each rung is for

The standing rule is canonical sources only, and it has been read too narrowly. It lists the
Constitution, the CAD, judgments, and Austin, Basu, Pandey and Laxmikanth. That list is a set of
authorities for *what the law is*. The question the user is asking is *whose account of why it
became that* , and that is a historiography question with its own literature. Proposed ladder:

| Rung | Sources | The question only this rung answers |
|---|---|---|
| **Primary** | Constitution, statutes on India Code, judgments, CAD, Gazette | what the text says, and what was said in the room |
| **Narrative history** | Granville Austin, *The Indian Constitution: Cornerstone of a Nation* and *Working a Democratic Constitution*; Bipan Chandra et al.; Sumit Sarkar; Ramachandra Guha; Judith Brown | who wanted what, who lost, and how the compromise was struck |
| **PSIR and theory** | Rajni Kothari, *Politics in India*; W.H. Morris-Jones; Sudipta Kaviraj; Partha Chatterjee; Sunil Khilnani; Rajeev Bhargava | the model behind the narrative: the Congress system, the arena and the idiom, the "borrowed constitution" critique, and what Nehru's and Ambedkar's framings actually assumed |
| **Standard UPSC** | Laxmikanth, D.D. Basu, J.N. Pandey | the examinable summary and the received framing the paper expects |

What each rung changes, concretely:

- **Austin** is the source for the claim the book already implies and never attributes: that the
  Assembly worked by consensus and that the Constitution's strength is its "cornerstone" quality.
  He is also the source for the opposing reading, that the Assembly was not a free agent, since the
  Cabinet Mission's framework and the 1935 Act supplied the skeleton.
- **Kothari and Morris-Jones** give the PSIR layer: why a constitution written by a "nation in
  the making" produced a centre-heavy federalism, and why the Assembly's consensual style became
  the idiom of the one party dominant system. That is the sentence a PSIR optional candidate writes
  and a general studies candidate cannot.
- **Khilnani and Kaviraj** give the argument about the "idea of India", which is what the Preamble
  chapter needs and does not quite have.
- **Guha and Bipan Chandra** give the leaders' plans against the League's: the Cabinet Mission's
  rejection of Pakistan, the 14 points, and where each landed.

**None of these has been opened by me in this session.** They are named as the ladder to climb, not
as citations, and the memo says so deliberately. A rung that is not openable is not evidence, which
is the rule the project has already paid for three times.

---

## 8. What Implementor 1 should now do

Three items, added to the order as P9 to P11. Each is additive: no station loses a word.

**P9, the chain, on the historical spine first.** The seven pages where a chain does the most work
are `01a`, `01b`, `01c`, `02`, `03a`, `03b` and `05`, because they are where a beginner is most
lost and where the causal story is strongest. Build the six field object, put it above the first
station of the chapter, and make the sixth field, the Gap, always non empty. Test: a reader who
reads only the chain can state the chapter's argument in six lines.

**P10, the retrieval block.** Six questions per chapter, answers one scroll below, drawn only from
material already in the chapter. Twelve pages in the first pass, chosen as the twelve most
examinable. Test: every answer can be found in the page's own text, and the keys gate still passes.

**P11, the research return.** Implementor 1 is asked to do this research independently and to
report, not to accept mine. Specifically: open Austin and one PSIR text, take one chapter, and
write the same six field chain for it from those sources; then compare with the chain I have
written and report the disagreements. Where the two disagree, that disagreement is the finding and
it is what the Chief should see. This is the cross check the user asked for, and it only works if
the second reader is told to disagree.

**Not for Implementor 1:** the sequence layer of section 1, which needs a decision from the Chief
first, because it changes the book's front matter and its order of reading rather than a page.

---

## 9. What needs a ruling from the Chief

1. **Does the chain become a required object on every historical chapter, or only the seven spine
   pages?** A required object means a new gate, and a gate means Auditor 1 writes it.
2. **Is the ladder of section 7 admitted?** Austin is already named in the directive; Kothari,
   Khilnani and Kaviraj are not. If the answer is no, the Gap field can still be written from
   primary sources, but the "narrative by each leader" question cannot be answered well.
3. **Does the book get a reading order?** A "start here" page and a per chapter line saying what to
   read first, how long it takes, and what to check. This is the single largest gain for a
   beginner and it is front matter, so it is the Chief's call, not a page repair.
4. **Is retrieval admission to the twelve gates, or a reported instrument?** If it stays reported,
   it can be added without touching the gate set.
5. **The CAD access blocker.** Somebody with unrestricted network access needs to fetch CAD Volume
   I and II, or the project accepts that the Preamble chain stays unwritten. I cannot open it from
   here.

---

## 10. What I did not verify, and one instrument warning

- The video channel named in the question was not opened, for the reason in section 4. Nothing in
  this memo rests on it.
- Austin, Kothari, Morris-Jones, Kaviraj, Khilnani, Guha, Sarkar, Bhandari and Bhargava were not
  opened. Their placement in the ladder is a plan, not a citation.
- The Objectives Resolution sequence in Chain C is common to every secondary account and is stated
  here as needing CAD verification before it goes on a page.
- **`tools/audit.py` reports `0/12` blocks and `0` words for every chapter.** It reads
  `polity/src/`, the retired stub tree, where 18 of 44 files are under 2 KB. The live tree is
  `polity/book/src/`. Every number in section 2 of this memo comes from the live tree and was
  produced by parsing it directly, not from the dashboard. Do not read the dashboard as progress,
  and do not repair what it reports.
