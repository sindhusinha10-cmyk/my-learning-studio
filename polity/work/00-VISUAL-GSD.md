# The visual programme

A plan for every kind of picture this course needs, written in the GSD form: the goal, the
steps, and the definition of done. It replaces the earlier sketch in `00-VISUAL-PLAN.md`, which
described five layouts and a seat grammar; that document stays where it is as the record of how
the grammar was argued, and this one is the working plan.

---

## G · Goal

Every chapter of the course carries figures that a reader can redraw from memory a day later,
each answering one question and each labelled with the kind of picture it is. The course stops
being prose with diagrams attached and becomes a sequence of explained pictures with the prose
written around them.

The test of the goal is not the number of figures. It is that a reader who looks only at the
figures of a chapter can tell the story of that chapter in order, and that no figure exists which
could be deleted without losing an argument.

## S · Scope

In scope: the nine chapters still to be written (19 to 27), the final practice chapter, the repair
of every figure that fails the contract in chapters 01, 03, 04 and 08, and the retrofit of the
newer picture kinds into chapters 12 to 18 where they carry an argument that is currently prose.

Out of scope: photographs and raster illustrations, which the standing rule forbids, and any
figure that needs data we cannot source.

## D · Done

A chapter is visually done when all of the following are true, and the check is a person looking
at rendered images, not a script.

1. It carries six to nine figures, of at least four different kinds, one of them a plate.
2. One figure is about Madhya Pradesh and one is about current affairs, in the manner of the
   chapters already written.
3. Every figure is labelled with its kind in the built page, and its caption states the answer
   rather than the subject.
4. Every figure has a note inside the frame that says what the reader is looking at.
5. Every planned key in the register exists in `figures_all.py` and is used in the source page.
6. `figcheck` reports no failure for the chapter, `check_chapter` passes, and every figure has
   been rendered to PNG and looked at.
7. No number in a figure is absent from the prose or from the corpus, and any fact from outside
   the shelf carries the double dagger.

---

## 1 · Where we are, measured

| Measure | Now |
|---|---|
| Figures in the built course | 381 |
| Figures failing the contract | 52 |
| Chapters passing `check_chapter` | 18 of 29 |
| Chapters written | 20 pages, of which 18 pass and two are the old chapter 1 and the mains lab |
| Chapters still unwritten | 19, 20, 21, 22, 23, 24, 25, 26, 27, and the practice chapter |
| Layouts in use | tree 50, timeline 44, flow 42, stack 34, story 32, cascade 26, delta 20, matrix 16, bars 14, ladder 12, seats 8, actors 6, demand 6, plus five hand built layouts in chapter 1 |

The distribution is the problem. Trees and timelines are over used, and three kinds of picture
that a polity course needs most are missing altogether: the courtroom, the dated event, and the
number panel. Those three have now been built and are described below.

## 2 · The family of pictures, and what each one is for

Seventeen kinds. The layout name is the function in `figkit`, so a chapter writer chooses a
kind by choosing what question the reader must be able to answer.

| # | Kind | The question it answers | Layout | Example |
|---|---|---|---|---|
| 1 | Flowchart | in what order does this happen, and where does it fork? | `flow` | how a bill becomes an Act |
| 2 | Tree | what are the parts of this scheme? | `tree` | the jurisdictions of the Supreme Court |
| 3 | Timeline | when did this change, and what came next? | `timeline` | five dates that changed the Court |
| 4 | Cascade | what happens at each stage, and what does each stage do? | `cascade` | the four month machine in a state |
| 5 | Ladder | what did each case add to the one before? | `ladder` | Article 21 from procedure to substance |
| 6 | Stack | what is the rule at each layer, widest at the bottom? | `stack` | the five locks on judicial independence |
| 7 | Comparison matrix | which of two axes does this case fall in? | `matrix` | who a right binds |
| 8 | Delta | what changed, and what stayed the same? | `delta` | the High Court before and after 1950 |
| 9 | Bars | how big is each quantity against the others? | `bars` | the Court growing from eight to thirty four |
| 10 | Seats | who was in the room, and could the government be outvoted? | `seats` | the Assembly of 230 |
| 11 | Demand plate | what did a group ask for, and what did the statute give? | `demand` | five courts Parliament invented |
| 12 | Actors | who deals with whom, and in which direction? | `actors` | the Governor between two masters |
| 13 | Story plate | how did this episode run, beat by beat? | `story` | nineteen months and the repair |
| 14 | Courtroom | who sat, what was argued, what was held, who dissented | `bench` (new) | Punjab, 10 November 2023 |
| 15 | Event card | what happened on this date, why, and what followed | `event` (new) | 16 December 1992 in Bhopal |
| 16 | Number panel | three or four numbers, each with the sentence it proves | `stat` (new) | fifty three posts, thirty three judges |
| 17 | Seat funnel | who could vote, and how did the electorate widen? | to build | the franchise, 1909 to 2024 |
| 18 | Before and after | what existed on either side of this one instrument? | `switch` (new) | 1773 before and after |
| 19 | Defect chain | what did this instrument settle, what hole did it leave, and what did the hole cause? | `chain` (new) | six Acts, six crises |
| 20 | Meeting room | who was in the room, what did each want, and what would each not give? | `room` | Simla, 1 October 1906 |
| 22 | Dossier | the same storyboard with its cast: who was in it, the office each held, and what each wanted | `storyboard` with `cast` | the revolt of 1857 |
| 23 | Answer sketch | the diagram a candidate draws in the margin of a mains answer, drawn rough on purpose | `rough_box`, `rough_arrow` | 1935 gave, 1950 kept |
| 21 | Storyboard | why it happened, what was done, on what terms, and what followed, each beat carrying its own glyph | `storyboard` (new) | the Treaty of Allahabad, 1765 |

The courtroom is the most important of the three new ones, because this course is examined on
cases and until now a case has always been handled as a paragraph or as a rung on a ladder. The
bench above, the question at the bar, the two parties arguing upward into it, and the holding
below is the shape of the thing itself.

The storyboard is the answer to the question the reader asked of the Treaty of Allahabad in
October 2026: what happened, why did it happen, on what terms, and what did it change. Four or five
panels read downwards, each opened by a line glyph that names the kind of fact in it (a battle, a
document, a payment, a ledger), and a strip of five numbers at the foot for the figures worth
carrying away. It is the layout for any event that has to be understood as a transaction rather than
as a date, and chapter 1 carries the first one.

The event card is the answer to a standing instruction: any event, however small, gets its own
visual. A dated fact drawn as a card can sit beside a paragraph of four lines and still carry
when, where, what, why and what followed.

The number panel exists because a figure with a single number in it is not a chart. Three numbers
with the sentence each proves is an argument, and it is the cheapest way to make a Madhya Pradesh
block visual without inventing data.

## 2B · The audit response, 25 October 2026

An external audit of chapter 1 (`polity/prompts/01 audit reponse from different ai.md`) scored the
chapter at 100 on its own rubric and then made one accusation that the figures had already earned:
the chapter had the right information arranged as a textbook, with statistics where a room should
be. Its visual plan named seven categories, three of which this course did not have a layout for.
Those three are now built and used.

1. **Before and after panels**, layout `switch`. One statute, the world on either side of it, and
   the statute itself as the hinge between the panels. Four are in chapter 1 (1773, 1858, 1919,
   1947), and they are stacked rather than split, because a side by side split leaves each half too
   narrow for the five facts that make the change worth seeing.
2. **Defect chains**, layout `chain`. Every instrument settles something, leaves a hole, and the
   hole causes the next crisis. This is the causal law of the chapter drawn as a machine, and it is
   the one picture that answers the mains question about whether the British gave India self
   government.
3. **Meeting rooms**, layout `room`. Who sat there, what each wanted, what each would not give, and
   what came out. Simla in 1906 is the first; the Lucknow Pact of 1916, the Round Table of 1931 and
   the Poona Pact of 1932 are the obvious next three, and the register should carry them.

The audit's factual claims were checked against Laxmikanth and the record before anything was
adopted, and two of them needed care. The Assembly of 1919 is 145 seats of which 41 were nominated
and 104 elected, not the reverse: the chapter's existing practice question (a) is correct and the
primary record agrees. The audit's account of that Assembly as "104 elected" is right, and its
one line summary of the 1909 council as enlarged from sixteen to sixty is exactly the source's
figure. The audit's use of the number 565 for the princely states is a convention, not a count
anyone made; the chapter continues to say "some five hundred and sixty" and marks it.

What the audit did not do, and what this course will not do on its evidence, is replace argument
with scene setting. A room panel that says who was present and what each wanted is evidence; a
plate that says what it felt like to be there is not, and the standing rule against invented scenes
still holds.

### What chapter 19 forced, 25 October 2026

Chapter 19 is the first chapter written after the layout repairs of the audit response, and it
broke five of the layouts that the earlier chapters had been using inside their margins. Each
break was repaired in `figkit.py` rather than in the figure, so every later chapter inherits it.

1. `actors` placed its link arrows on a fixed 26 pixel pitch whatever the row height was, so on a
   figure with three rows a side the arrows floated between rows. It now measures from `row`.
2. `flow` ended 9 pixels above the bottom edge and `cascade` 16 pixels short, both clipping the
   note band. Both now clear it.
3. `timeline` sized its canvas without reference to how many lines its last caption takes, so a
   three line caption was cut. The height is now derived from the wrapped last label.
4. `delta` drew a long action label straight across the gap between its panels and did not wrap
   its items. Items wrap inside the panel now, the action caption is anchored below the arrow and
   wrapped to the gap, and the layout stamps `data-kind="plate"` so the text ceiling does not
   reject a plate that is supposed to be dense.
5. `bench` let the dissent band sit on the note band; the frame now carries 22 pixels of clearance.

Two figures were rebuilt rather than repaired. `ch19-repugnancy` began as a `flow` and became a
`tree`, because repugnancy has three outcomes and not a single path, and the assent branch is the
one students lose marks on. `ch19-chain` is a `cascade` because the chapter's central argument is
that a higher share does not close a fiscal gap: each link must be seen to cause the next.

**Figures built that were not planned.** The plan named eight. The chapter needed sixteen, and the
eight that were not planned are the ones carrying the argument: the three ledgers, the repugnancy
tree, the command chain into Article 365, the sixteen Commission weights, the two courtrooms, the
cascade and the current affairs rail. The register and `tools/plancheck.py` agree; 61 figures remain
unbuilt across chapters 20 to 27.

## 2A · The rule now in force

The scope decision taken on 24 October 2026, in the user's words, and it overrides any earlier
suggestion of a cap:

1. **Every case discussed in any chapter gets a courtroom figure**, with the parties on both sides,
   wherever the argument needs them. There is no count. Five in a chapter or fifty in the course are
   both acceptable; what is not acceptable is a case that carries an argument and is left in prose.
2. **The same applies to every other kind of picture.** A story that happened gets a story plate or
   an event card. A tragedy gets an event card and, where the sequence matters, a cascade. A process
   gets a flowchart. A sequence of dates gets a timeline. A set of numbers gets a bar chart or a
   number panel. A comparison gets a delta or a matrix. A scheme gets a tree. An institution with
   layers gets a stack.
3. **Several figures for one episode are normal.** A single event may need an event card for the
   moment, a courtroom for the litigation, a cascade for what followed and a timeline for where it
   sits. Each answers a different question; none repeats another.
4. **The choice of figure follows the question, not the chapter's quota.** The register records what
   is planned; the plan is revised upward whenever reading a chapter shows an argument without a
   picture.

The ten courtrooms already placed under this rule are listed in the register under the retrofit, and
they are the template: bench, question, two parties, holding, dissent, and a note saying why the case
belongs to that chapter.

### The chapter 1 additions of 25 October 2026

The new audit material for chapter 1 was checked before anything was built, and the check is in
`polity/work/01/17-audit-check-2026-10-25.md`. Two figures came out of it, both of them shapes the
course did not have in chapter 1:

| Key | Kind | The question |
|---|---|---|
| `ch01b-strategy` | demand (plate) | which method did each section of the national movement use, and what did the Raj give back? |
| `ch01b-lineage` | cascade (plate) | how did one power, the ordinance, travel from 1861 to Articles 123 and 213? |

The strategy figure is a `demand` because the movement's methods are a set of asks with verdicts, and
the verdict is the argument. The lineage figure is a `cascade` because a lineage is a sequence with
a reason at each join, and the reason here is the clock: six months in 1861, six weeks in 1950.

Two proposed visual modes were refused, and the refusal is the same one the audit met in October:
a reconstructed newspaper front page and a protest poster are invented documents, and the standing
rule forbids inventing scenes, objects and numbers. What the chapter gained instead is the lineage
drawing, which is the mode that was genuinely missing.

## 3 · The contract every figure obeys

These are the rules already enforced by `figcheck`, restated because a plan is where they belong.

1. One question per figure, stated in the title as a claim or a question, never as a label.
2. A structural mark: an arrow, an axis or a node link. A panel of sentences in a border is not a
   figure.
3. At most 22 text nodes, or 60 in a plate that carries prose by design.
4. Nothing below 11px, no style block, no CSS variable, no external image, no HTML inside the SVG.
5. An aria label that states the relation, at least forty characters.
6. Fourteen pixels of room below the lowest baseline.
7. A note band inside the frame beginning with the words "what this shows".
8. Colour never carries the only signal; every category also has a label and a count.
9. The caption states the answer, not the subject.
10. A figure sits within two screens of the paragraph that needs it.

Six tones carry fixed meanings across the whole course, so the reader learns the key once:
crimson for the thing that acts with authority, indigo for the rule or the office, green for the
result or the institution, amber for the process, gold for the caution or the note, and slate for
what is appointed rather than elected.

## 4 · Chapter by chapter, the figures and the question each one answers

Every chapter below gets six to nine figures, at least four kinds, one plate, one Madhya Pradesh
figure and one current affairs figure. The keys are registered in
`polity/work/00-FIGURE-REGISTER.json`, and `tools/plancheck.py` reports any planned figure that
has not been built or has been built and not used.

### Chapter 19 · Centre and state relations

Built 25 October 2026: sixteen figures, all placed, all rendered and looked at.

| Key | Kind | The question |
|---|---|---|
| `ch19-three` | stack | what does each of the three ledgers actually decide? |
| `ch19-lists` | bars | how are the three lists weighted, and which one has grown? |
| `ch19-repugnancy` | tree | Article 254, the assent, and the two ways a state law still dies |
| `ch19-instruments` | demand | five ways Parliament reaches into a state, and what each one needs |
| `ch19-command` | flow | from an administrative direction to Article 365 |
| `ch19-money` | actors | which way does money move, and who decides the share? |
| `ch19-devolution` | bars | how the states' share of the divisible pool rose from 32 to 41 per cent |
| `ch19-criteria` | delta (plate) | what the 15th Commission weighed, and what the 16th weighs instead |
| `ch19-gst` | flow | how the GST Council decides, and where the veto sits |
| `ch19-bench-wb` | bench | *West Bengal v. Union of India*, 1962: is India federal at all? |
| `ch19-bench-mohit` | bench | *Mohit Minerals*, 2022: is the Council's advice binding? |
| `ch19-story` | story | four commissions and the same complaint |
| `ch19-timeline` | timeline | five dates in the quarrel over the federal balance |
| `ch19-chain` | cascade (plate) | why the fiscal gap survives a 41 per cent share |
| `ch19-mp` | stat | what 7.35 per cent means for one state's budget |
| `ch19-ca` | timeline | the last four years in five beats |

### Chapter 20 · Inter state relations

| Key | Kind | The question |
|---|---|---|
| `ch20-water` | flow | the route from a river dispute to a tribunal award and its enforcement |
| `ch20-councils` | tree | the Inter State Council, the zonal councils and what each may do |
| `ch20-compacts` | demand | four articles by which states may act together, and what each requires |
| `ch20-cauvery` | bench | what the Court held when a state refused to obey a tribunal |
| `ch20-story` | plate | one river, four states, a hundred years of argument |
| `ch20-timeline` | timeline | the water disputes that made the law |
| `ch20-mp` | stat | the Narmada, and the state that shares it with three others |

### Chapter 21 · Local government

| Key | Kind | The question |
|---|---|---|
| `ch21-pyramid` | ladder | the three tiers, and what the 73rd and 74th Amendments added to each |
| `ch21-subjects` | stat | twenty nine subjects and eighteen, and how few of them are actually devolved |
| `ch21-reservation` | stack | who must be represented, and for how long the rotation lasts |
| `ch21-money` | actors | the four ways a panchayat is funded, and which of them it controls |
| `ch21-election` | flow | from the State Election Commission to the first meeting of the panchayat |
| `ch21-story` | plate | why the amendments came in 1992 and not in 1950 |
| `ch21-timeline` | timeline | community development to the 74th Amendment |
| `ch21-mp` | stat | the state's panchayat structure by the numbers |

### Chapter 22 · Union territories, scheduled and tribal areas

| Key | Kind | The question |
|---|---|---|
| `ch22-uts` | tree | eight territories, and which three have a legislature |
| `ch22-delhi` | flow | how Article 239AA splits power, and where the Lieutenant Governor sits |
| `ch22-fifth` | stack | what the Fifth Schedule requires of a Governor, layer by layer |
| `ch22-sixth` | tree | the autonomous councils, and the four subjects they may legislate on |
| `ch22-pesa` | bench | what the Court held about consulting the gram sabha |
| `ch22-story` | plate | a schedule written for one kind of district |
| `ch22-timeline` | timeline | from the excluded areas of 1950 to PESA and after |
| `ch22-mp` | stat | the state's scheduled districts, and who is consulted in them |

### Chapter 23 · Constitutional bodies

| Key | Kind | The question |
|---|---|---|
| `ch23-map` | tree | every body the Constitution creates, sorted by who appoints it |
| `ch23-removal` | flow | how a member of the Public Service Commission is removed, and why it is hard |
| `ch23-cag` | stack | the four roles of the Comptroller and Auditor General |
| `ch23-ec` | bench | what the 2023 Act changed, and what the split verdict of 2026 left open |
| `ch23-fc` | bars | what the Finance Commissions have awarded, from the first to the fifteenth |
| `ch23-story` | plate | the Election Commission from one commissioner to three |
| `ch23-timeline` | timeline | five moments in the life of a constitutional body |
| `ch23-mp` | stat | the state's own commissions and their caseload |

### Chapter 24 · Non constitutional bodies

| Key | Kind | The question |
|---|---|---|
| `ch24-map` | tree | the statutory, executive and advisory bodies, and what makes each one different |
| `ch24-nhrc` | flow | the route of a complaint, and where it stops |
| `ch24-cbi` | stack | consent, general and specific, and what happens when a state withdraws it |
| `ch24-lokpal` | tree | who sits on the Lokpal, and who investigates whom |
| `ch24-story` | plate | the consent withdrawal of the last decade |
| `ch24-timeline` | timeline | the CVC, the NHRC, the CIC and the Lokpal |
| `ch24-mp` | stat | the state's human rights commission and its disposal rate |

### Chapter 25 · Regulatory and quasi judicial bodies

| Key | Kind | The question |
|---|---|---|
| `ch25-map` | tree | the regulators, the tribunals and the commissions, sorted by function |
| `ch25-tribunal` | stack | what a tribunal may do, and what the Court has insisted it may not |
| `ch25-appeal` | flow | the route from a tribunal order to the High Court and the Supreme Court |
| `ch25-story` | plate | the Tribunals Reforms Act, and the cases that followed it |
| `ch25-timeline` | timeline | the tribunal movement from 1985 to now |
| `ch25-mp` | stat | the state's consumer commissions and their pendency |

### Chapter 26 · Elections and representation

| Key | Kind | The question |
|---|---|---|
| `ch26-funnel` | funnel (to build) | who could vote in 1952 and who can vote now |
| `ch26-loksabha` | seats | the eighteenth Lok Sabha, seat by seat |
| `ch26-process` | flow | from the notification to the declaration, and where a challenge lies |
| `ch26-reform` | demand | the reform the Commission asked for, and what the statute did |
| `ch26-story` | plate | the election of 2024 in five beats |
| `ch26-timeline` | timeline | the Representation of the People Act and its amendments |
| `ch26-mp` | stat | turnout, seats and the women's reservation in one state |

### Chapter 27 · Administration and governance

| Key | Kind | The question |
|---|---|---|
| `ch27-services` | tree | all India, central and state services, and who controls each |
| `ch27-pleasure` | stack | Articles 309, 310 and 311, and the protection at the bottom |
| `ch27-rti` | flow | a request, an appeal and a penalty, in order |
| `ch27-missions` | demand | what a mission promises and what it is measured on |
| `ch27-story` | plate | one civil servant, one inquiry, and Article 311 |
| `ch27-timeline` | timeline | the administrative reforms from 1947 to now |
| `ch27-mp` | stat | the state's administration by the numbers |

### Chapter 28 · The practice chapter

| Key | Kind | The question |
|---|---|---|
| `ch28-traps` | matrix | the four ways a prelims question is made to look right |
| `ch28-answer` | ladder | the four moves of a mains answer, and what each paragraph must do |
| `ch28-syllabus` | tree | which chapter answers which part of the syllabus |

## 5 · The retrofit into chapters 12 to 18

Those chapters are written and pass the checks, but they use trees, flows and stacks, and they
have no courtroom, no event card and no number panel. Nine figures close the gap.

| Key | Kind | Where | The question |
|---|---|---|---|
| `ch12-stat` | stat | 12.1 | how many electors, how many votes, and what an MLA's vote is worth |
| `ch13-bench` | bench | 13.4 | what the Court held about a bill kept on the Governor's desk |
| `ch14-event` | event | 14.9 | 8 April 2025, when ten bills were deemed assented |
| `ch15-stat` | stat | 14.1 | two hundred and thirty seats, one House, one nominated member gone |
| `ch16-bench` | bench | 15.2 | the Second Judges case, argued and held |
| `ch17-stat` | stat | 16.12 | fifty three posts, thirty three judges, twenty empty |
| `ch18-event` | event | 17.10 | 25 June 1975, the proclamation and what followed |

## 6 · The order of work

Each step ends with a commit, and the commit message names the pictures.

| Step | Work | Why in this order |
|---|---|---|
| 1 | Register, `plancheck`, and the three new layouts | the register is what makes the plan enforceable |
| 2 | Retrofit of the nine figures in chapters 12 to 18 | it proves the new layouts on pages that already pass |
| 3 | Repair the failures in 01, 03, 04 and 08 | the failure list grows every time a chapter is added |
| 4 | Chapters 19 and 20 with their figures | the two federalism chapters share a grammar |
| 5 | Chapters 21 and 22 | local government and the schedules are one subject in two halves |
| 6 | Chapters 23, 24 and 25 | the bodies, which are the same picture three times |
| 7 | Chapters 26 and 27 | elections and administration, the last of the syllabus |
| 8 | The practice chapter, and the answer maps | it needs the other twenty seven chapters to exist |
| 9 | The funnel layout, and the 3A empty seats | the last of the visual debt |

## 7 · Debt, and what is owed on it

| Debt | Owed because | The fix |
|---|---|---|
| `tools/seat_data.py` | the seat boards are still hand fed, so a number can drift from the prose | one record per body with a source |
| The `funnel` and `shift` layouts | the franchise story has no picture and the Act to Act change has none | build both, then use them in 26 and in 1B |
| The 1909 board | the chapter tells the story of sixty seats in prose | a seats figure from the data file |
| 3A's ninety three empty princely seats | it is the chapter's central argument and it is a sentence | the `absent` idiom already designed in the first plan |
| Fifty two failing figures | mostly legacy panels with no structural mark | repair or replace, chapter by chapter, from step 3 |
| Chapter 1's missing Madhya Pradesh block and one dash | it is the only written chapter that fails the scorecard | one section and one punctuation fix |

## 8 · How the plan is checked

`tools/plancheck.py` reads the register and reports three things: planned keys that are not yet
built, built keys that are not used in a chapter, and chapters whose figure count is below the
contract. It exits non zero with `--strict`, so the same command can be used before a commit.

The register is a JSON file rather than prose so that a future session can add a figure to a
chapter by adding one line, and so that a figure which is deleted from a chapter leaves a record
of having been planned.

## 9 · What a reader should be able to do at the end

Take the figures of a chapter, in order, and tell its story. For chapter 19 that means seeing the
three lists, then the five instruments, then the money moving, then the share rising; for chapter
26 it means seeing who could vote in 1952, then the House of 543, then the process, then the
promises and the statute. That is the whole standard, and everything in this plan serves it.

### The dossier rule, 26 October 2026

The reader's objection was specific: a treaty or a movement was covered as a cause and an effect, with
nobody in it. From this date every treaty, rising, statute or settlement that the chapter treats as an
event carries a **dossier**, which is a storyboard with a cast. The cast gives, for each principal, the
name, the office held and the thing that person wanted, because a Public Service examination asks who
held what, not only what happened. The party that was absent is named as absent.

Two further rules follow from the same objection. A chart carries the information that explains it, not
only the shape of it. And a fact is stated once, in the place where it is argued, and referred to
elsewhere by article or section number rather than restated.

### The visual plan of chapter 1, closed, 26 October 2026

`polity/work/01/05-visuals.md` asked for twelve drawings and seven pictures. All seven pictures
exist and are placed. The twelve drawings were not all built: the part timelines (01-D1c, 01-D2c,
01-D3c, 01-D4c), the story of the chapter argument (01-S1), the Simon matrix (01-D2b), the two level
proposal (01-D2) and the before and after of power (01-D4b) were missing, and are now built as
ch01-story-survival, ch01-tl-part1 to part4, ch01-tl-1935, ch01-tl-1947, ch01-simon and
ch01-holdpower. The rule that follows is the plain one: a figure named in a blueprint and not built
is a debt, and the register carries it as one until the drawing exists.
