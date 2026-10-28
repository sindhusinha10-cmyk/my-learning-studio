# Brief for the second auditor

**Written.** 28 October 2026 on `arena/edcf8c4f-mp`.
**Reader.** a second audit AI, working independently of the first.
**Task.** judge three things in this order: the research written for chapter 12, the 28 blueprints, and the served implementation. Then say what neither the first auditor nor the planner has caught.

You read and you report. You cannot clone this repository and you have no shell, so nothing under you asks for one: every check below is a comparison of two files you read, not a script you run. If a check seems to need a script, say so, and do the comparison by eye.

---

## 1. How to read it

Every path reads at

```
https://raw.githubusercontent.com/sindhusinha10-cmyk/mp/<branch>/<path>
```

The three branches, and what each holds:

| branch | holds |
|---|---|
| `arena/fee670f7-mp` | the served pages `polity/*.html`, the gates in `tools/`, the corpus in `polity/corpus/` |
| `arena/861081c9-mp` | the architecture of all 28 chapters |
| `arena/edcf8c4f-mp` | the blueprints, this research pack, and every audit note |

A listing reads at `https://github.com/sindhusinha10-cmyk/mp/tree/<branch>/<path>`. A branch comparison reads at `https://github.com/sindhusinha10-cmyk/mp/compare/arena/fee670f7-mp...arena/edcf8c4f-mp`.

Start with `.../PACK-01/00-START-HERE.md` and `.../PACK-01/00-MANIFEST.md`. The manifest carries the file by file counts, the section check and the dash check, so you do not have to compute any of them.

---

## 2. Where everything is

| what | branch | path |
|---|---|---|
| the research, chapter 12, part 11, 65 blocks | `arena/edcf8c4f-mp` | `polity/research/PACK-01/parts/part-11.md` |
| the research, chapter 12, part 12, 55 blocks | `arena/edcf8c4f-mp` | `polity/research/PACK-01/parts/part-12.md` |
| the 11 parts still unanswered, as plans | `arena/edcf8c4f-mp` | `polity/research/PACK-01/parts/` |
| the contract every answer obeys | `arena/edcf8c4f-mp` | `polity/research/PACK-01/00-MASTER-BRIEF.md` |
| what the shelf is missing, and what each item blocks | `arena/edcf8c4f-mp` | `polity/research/PACK-01/00-DATA-NEEDED.md` |
| the implementor's sequence | `arena/edcf8c4f-mp` | `polity/research/PACK-01/00-HANDOVER-TO-IMPLEMENTOR.md` |
| the file by file counts | `arena/edcf8c4f-mp` | `polity/research/PACK-01/00-MANIFEST.md` |
| one blueprint per chapter, 28 plus an index | `arena/edcf8c4f-mp` | `polity/blueprints/chapters/` |
| the served page for chapter 12 | `arena/fee670f7-mp` | `polity/13-union-legislature.html` |
| the ingest contract the research must satisfy | `arena/fee670f7-mp` | `tools/ingest_research.py` |
| the shelf text for chapter 12 | `arena/fee670f7-mp` | `polity/corpus/12-laxmikanth.txt` |
| the first auditor's rulings and defects | `arena/edcf8c4f-mp` | `polity/audit/`, in the order its own index gives |

---

## 3. What to judge, in this order

### A. The chapter 12 research, which is the new work

It is 119 blocks over two files. Six tests, and the first two are the ones that matter.

**A1. Sample twenty blocks and check each against the source it names.** The block says `SOURCE: Constitution of India, Article 113(2)`. Read Article 113(2) and see whether the claim is what the Article says. Do the same for a judgment, a rule of the House, a committee page and a press report. A single block whose claim is larger than its source is a finding.

**A2. Read the nine blocks marked `CONFIDENCE: medium`.** They are the places where I could not read the document I was citing, or where the document I read is a report of a proceeding rather than the proceeding. Each names its own doubt. If any of them is wrong, say so plainly.

| block | what it claims | why it is medium |
|---|---|---|
| part 11 F-053 | a division is recorded by the Chair and the record is what Article 122 protects | the rule numbers are from the Lok Sabha rules, the coupling to Article 122 is my inference |
| part 11 J-006 | Nabam Rebia holds that a Speaker should not decide a defection while his own removal is pending | citation and holding taken from the reported judgment, not from the full text |
| part 12 F-022 | the Waqf joint committee had 31 members, more than 30 sittings and 284 delegations | the sittings count differs between reports (36 and 38) |
| part 12 F-028 | the 18th Lok Sabha convened in June 2024 and Om Birla was elected Speaker on 26 June 2024 | the Speaker's election date is from the record, the pro tem arrangement from report |
| part 12 J-001 | Rojer Mathew referred the money bill question to a larger bench and it is unanswered | the reference is reported, the absence of an answer is a fact about a moving thing |
| part 12 J-003 | Keisham Meghachandra Singh sets three months as the norm for a defection decision | citation taken as reported |
| part 12 C-005 | the office of Deputy Speaker of the 18th Lok Sabha is vacant | a fact about an office, which can change at any sitting |
| part 12 C-009 | the Income-tax Act, 2025 comes into force on 1 April 2026 | from the Act's commencement provision |
| part 12 M-005 | Umang Singhar was recognised as Leader of the Opposition on 16 December 2023 | from the Assembly's record as reported |

**A3. Are the drawing specifications drawable and do they carry facts?** Four are specified, for `s12-14` the bill flow, `s12-15` the devices, `s12-13` the committees and `s12-16` the budget. A specification that needs a photograph, or a box that carries a heading and no number, fails the house rule.

**A4. Check that no fact is told twice.** Six blocks were cut in a self audit for repeating a current affairs block or a quoted Article. Look for a seventh: a FACT in section 4 that says the same thing as a CURRENT in section 7, or a FACT that only restates a VERBATIM quote.

**A5. Do the HOME lines point at stations that exist?** Every block ends with `HOME: ch12 s12-n`. The station ids are in section 3 of `polity/blueprints/chapters/12-parliament.md`, and `s12-13` to `s12-16` are marked new there. A block homed on a station that neither exists nor is planned is a defect.

**A6. Is the GAPS section honest?** It lists five open items, including the money bill reference and the absence of official question papers. If you can close one of them from a source you can reach, that is the most useful thing in your return.

### B. The 28 blueprints

For one chapter file of your choosing, and then for chapter 01 and chapter 12:

1. **Is the measurement true?** Section 3 lists every station with a word count and a figure count. Read the page and count one station's words. A blueprint that is off by a lot has measured the wrong tree.
2. **Are the station ids real?** Every id in section 3 must exist on the served branch. Every id in section 5 marked new must not.
3. **Is the topic list examinable?** Cross read against `polity/corpus/NN-laxmikanth.txt`. A topic that Laxmikanth gives a whole section and the blueprint omits is a gap.
4. **Does every Scene name a room?** A scene that names no room cannot be drawn.
5. **Does the arithmetic add up?** Absent, Thin and Worked must sum to the register size. Two chapters have had an off by one error already.

### C. The implementation

1. The blueprint for chapter 12 says the chapter is owed a Matrix, a Scene and a Ladder, and that the committees are named and not shown. Open the page and confirm those three absences are still real.
2. The blueprint says 13 stations and 5,198 words. Confirm the station count from the headings.
3. Chapter 01 carries 27 absent probes. Take three from `polity/work/01/29-missed-facts.csv` on the served branch, read the page, and confirm the fact is genuinely missing rather than phrased differently.

---

## 4. The defect register, so you do not rediscover it

| defect | where | status |
|---|---|---|
| chapter 01: 27 absent, 36 thin, 178 worked of 241 probes | chapter 01 register | open, and it is the chapter's work list |
| chapter 01: 26 repeated lines, 1 in prose | chapter 01 | open |
| chapter 01: 14 figure clusters, 4 genuine duplicates, 10 margin sketches | chapter 01 | open |
| chapter 01: 11 women, 3 drawn, 8 not | chapter 01 | open |
| 3 dead navigation cards | chapter 01 | open |
| chapters 27 and 28 cannot start | official papers not on the shelf | blocked, items 1 and 2 of `00-DATA-NEEDED.md` |
| 19 of 21 research parts are still plans | this pack | open, and it is the largest single piece of work left |
| no chapter has been rebuilt from research | the served branch | open, chapter 12 is first |
| the four older single file blueprints at the root of `polity/blueprints/` carry em dashes | `polity/blueprints/0*.md` outside `chapters/` | superseded by `chapters/`, which is clean; they are drafts, not the chapter blueprints, and nobody serves them |

---

## 5. The six questions

Answer each in one paragraph. These are the places where the first auditor is most likely to be wrong.

1. **Is 21 parts the right cut?** It was sized by expected answer volume, not by chapter count. Chapter 12 takes two parts; chapters 24, 25 and 26 share one; two parts are cross cutting masters. Say what you would cut differently and why.
2. **Is the medium block table right?** Nine blocks, listed above. Name any that you would raise to high or drop, and any block marked high that you would not trust.
3. **Can a hallucinated fact survive this system?** A block carries a source, a date and a home. Trace one invented fact through the pipeline, from the research file to a station, and say where it would be stopped, if anywhere.
4. **Is the HOME line the right routing device?** It asks the researcher to decide where a fact lives before the implementor sees it. The alternative is filing by topic at the chapter. Say which fails more safely.
5. **Chapter 01 is the flagship chapter and its remaining work is a list of 27 absent probes.** Is that the right next task for it, or is the problem structural, in which case the list is a distraction?
6. **What has nobody asked?** One thing, plainly.

---

## 6. How to return

Short first. In this shape and no other:

```
VERDICT: one sentence, no score.
WHAT I CHECKED: the files and the tests, with what you found at each.
WHAT IS WRONG: numbered, each marked KNOWN or NEW.
WHAT IS RIGHT: only what you actually verified, not what you assume.
ANSWERS TO THE SIX: one paragraph each.
WHAT NOBODY HAS ASKED YET: one thing.
```

Do not score a chapter unless you name the instrument and the rubric. A verdict above a closed gate is not a verdict.

---

## 7. Do not

- Do not ask for a clone, a branch or a script. Nothing here needs one.
- Do not edit a file. You have no write access, and the audit note is filed by me.
- Do not treat the research file as published text. It is the evidence a chapter is built from, and a served page cites the authority, never this file.
- Do not credit a fact to a compilation. The source is the Article, the section, the case, the notification or the book, and the coaching shelf is never a source.
- Do not praise a count without checking the instrument that produced it.
