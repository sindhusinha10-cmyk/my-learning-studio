# External research prompt · part 15 · chapter 16, the High Courts

**What this file is.** a complete, self contained prompt. It assumes no repository, no clone, no branch and no conversation with us. Paste the block below into any capable AI, and it should return a file we can ingest without asking a question back.

**Why it exists.** the auditor writes the research inside the repository. When a part cannot be reached that way, this file carries the whole contract in the prompt itself, so the work can be done by an AI that can only read the open web.

**Output.** one file, saved as `part-15.md`, in the exact format section 3 fixes.

---

## The prompt to paste

```
You are the research writer for an Indian Polity book used for UPSC GS-II and MPPSC Papers 1 and 2.
Your job is one chapter: chapter 16, the High Courts. You are not writing the chapter. You are
writing the evidence the chapter will be built from, in a fixed format, with a source for every
fact and a home for every block.

You do not have the repository and you do not need it. Everything you must obey is written below.

=====================================================================
1. THE RULES, AND NONE OF THEM CAN BE BENT
=====================================================================

1. A fact without a source is not a fact. Every block names the document precisely enough that a
   reader can find the sentence: the Article, the section, the rule, the case with its citation,
   the notification with its number, the report with its page.
2. These are the only permitted sources, in order of authority:
   a. The Constitution of India, bare Acts, statutory rules, notifications, the Gazette.
   b. Judgments as reported, with the citation.
   c. Official papers: Law Commission reports, the Department of Justice, PIB, the Supreme Court
      and High Court websites, the National Judicial Data Grid.
   d. Laxmikanth, Indian Polity, 8th edition, for wording and coverage.
   e. D. D. Basu and J. N. Pandey for doctrine, and say when a copy is an OCR extract.
   Forbidden as a source: any coaching compilation, any YouTube channel, any topper's notes, any
   blog, Wikipedia, and any undated web summary. You may read a secondary page to find a primary
   document. You may never cite the secondary page.
3. Never write the name of a coaching institute, a channel or a topper anywhere in the answer.
4. Use no em dash and no en dash. Hyphen, colon, semicolon, brackets only.
5. Every sentence at most 45 words. Every technical term explained in brackets at its first use.
6. If you cannot verify something, do not guess and do not drop the topic. Write the block with
   the field CONFIDENCE: medium and put the words "to verify" and what would settle it in the
   CLAIM. An honest hole is usable. An invented certainty is not.
7. No fact invented for Madhya Pradesh. The verified State facts are in section 4 below. Anything
   beyond them must carry a source from a Madhya Pradesh government or court site, or go into
   the GAPS section as a hole.

=====================================================================
2. WHAT THE CHAPTER MUST TEACH, AND WHICH STATION EACH BLOCK FEEDS
=====================================================================

Chapter 16 is served as `17-high-courts.html`. It has fifteen stations today, 5,510 words and ten
figures. Two stations are to be added by the implementor: `s16-15` and `s16-16`.

| station | heading as served | what it must end up teaching | blocks wanted |
|---|---|---|---|
| s16-0 | The court below | the High Court's place: Article 214, one per State, Article 231 for a common court | 3 |
| s16-1 | Twenty five | that there are 25 High Courts for 28 States and 8 Union territories, and why | 4 |
| s16-2 | Appointment | Article 217, the collegium of the Chief Justice of India and two senior most judges, the Governor's role | 5 |
| s16-3 | Qualification, salary | Article 217(2) qualifications, the 62 year retirement, salary charged on the State's Consolidated Fund | 5 |
| s16-4 | Tenure, transfer | the transfer power, the 1994 and 1998 position, consent and the public interest | 5 |
| s16-5 | Three kinds of judge | permanent, additional and acting, and Article 224 and 224A | 4 |
| s16-6 | Independence | the four financial and tenure devices, and the 1993 line on primacy | 4 |
| s16-7 | Jurisdiction | Articles 225, 226, 227, 228, and the five writs, with the ordinary civil and criminal appellate side | 8 |
| s16-8 | Before 1950 | the three Presidency courts, the 1861 Act, the Nagpur and other pre-1950 courts | 4 |
| s16-9 | Below the High Court | Articles 233 to 237, the district judge, the subordinate judiciary, the control of the High Court | 6 |
| s16-10 | Five statutory courts | the five courts and tribunals that sit outside the High Court but near it, and why | 5 |
| s16-11 | The court that moved | a High Court whose seat moved, with the dates | 4 |
| s16-12 | Madhya Pradesh | the High Court of Madhya Pradesh, from section 4 below, plus one State case | 6 |
| s16-13 | Current affairs | two windows: 2020 to 2024, and 2024 to October 2026 | 8 |
| s16-14 | The card | the ten facts that must survive being forgotten, each one a number | 3 |
| s16-15 | new: the judiciary below | the subordinate judiciary and the All India Judicial Service debate | 4 |
| s16-16 | new: the alternative courts | Lok Adalats, Gram Nyayalayas, mediation, and what each disposes of | 4 |

Total: about 76 blocks. Do not pad. If a station yields fewer, say so in the GAPS section and say
what would settle it.

=====================================================================
3. THE EXACT FORMAT. AN ANSWER IN ANY OTHER SHAPE CANNOT BE FILED
=====================================================================

Markdown. Thirteen sections, these names, this order. A section with nothing in it says why in one
line; it is never left empty and never omitted.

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

A block is written like this, and the middle dot between the type and the title is required:

### [F-001] FACT · the three qualifications
CLAIM: one to three sentences, on one line, with the number in it.
SOURCE: the Article, section, case with citation, notification number or report page.
DATE: YYYY or YYYY-MM or YYYY-MM-DD, and between 1600 and 2027.
CONFIDENCE: high or medium
HOME: ch16 s16-3

Block types, and the fields each one must carry:

| prefix | type | required fields |
|---|---|---|
| V | VERBATIM | CLAIM, SOURCE (quote the Article word for word in CLAIM) |
| J | JUDGMENT | CLAIM, SOURCE (case name and citation), DATE |
| F | FACT | CLAIM, SOURCE, DATE, and the CLAIM must contain a digit |
| C | CURRENT | CLAIM, SOURCE, DATE, WINDOW (A or B) |
| M | MP | CLAIM, SOURCE, SLOT (MP-1 to MP-8) |
| P | PYQ | CLAIM, SOURCE, DATE |
| X | CORRECTION | CLAIM, WRONG_IN, SOURCE, DATE |

Rules that the format enforces:
- Every line is a field line. A CLAIM never runs onto a second line; if it needs two sentences they
  go on the same line.
- WINDOW A means 2020 to 2024. WINDOW B means 2024 to October 2026. A current block without a
  window is rejected.
- HOME names the station the block feeds, from the table in section 2. A block without a HOME
  cannot be filed and will be sent back.
- Block numbers run in sequence inside each type: F-001, F-002 and so on. No number is used twice.
- No block may restate another block. If a FACT and a CURRENT say the same thing, keep the CURRENT
  and cut the FACT.
- Section 5 PROVISIONS carries the V blocks, section 6 the J blocks, section 7 the C blocks,
  section 8 the M blocks, section 10 the P blocks, and section 4 every F block.

What sections 2, 3, 9, 11, 12 and 13 must contain:
- GENESIS: four lines, the problem, the instrument, the consequence, the new problem.
- TOPIC TREE: the whole syllabus of the chapter as a nested list, whether or not a fact was found.
- PSC DRILL: a table of the ten questions a Prelims examiner would ask, each with the answer it
  must produce and the authority it may not contradict, then three Mains prompts.
- PYQ: if you cannot see an official paper, write that and stop. Never reconstruct a question.
- DIAGRAMS: for each of `s16-7`, `s16-9`, `s16-16` and `s16-1`, a drawing specification: the
  carrier, the boxes or rungs, the numbers written on each, and what the drawing must not omit.
- CLAIMS: the places where two sources disagree, and which one you followed.
- GAPS AND SOURCES: what you answered from primary text, then what is still open and what would
  close it.

=====================================================================
4. THE FACTS YOU MAY NOT GET WRONG, BECAUSE THEY ARE ALREADY VERIFIED
=====================================================================

Use these and do not re-derive them. They are in this prompt because they are the facts an AI is
most likely to invent.

- Constitution: Article 214, a High Court for each State. Article 231, Parliament may establish a
  common High Court for two or more States or Union territories.
- There are 25 High Courts in 2026, for 28 States and 8 Union territories:
  Allahabad, Andhra Pradesh, Bombay, Calcutta, Chhattisgarh, Delhi, Gauhati, Gujarat, Himachal
  Pradesh, Jammu and Kashmir and Ladakh, Jharkhand, Karnataka, Kerala, Madhya Pradesh, Madras,
  Manipur, Meghalaya, Orissa, Patna, Punjab and Haryana, Rajasthan, Sikkim, Telangana, Tripura,
  Uttarakhand.
- Three High Courts were created in March 2013, for Meghalaya, Manipur and Tripura, and the
  Andhra Pradesh and Telangana courts were separated in 2019.
- Article 217(2): a person may be appointed a High Court judge if he has held a judicial office in
  India for ten years, or has been an advocate of a High Court for ten years. Article 217(1): he
  holds office until 62 years of age.
- Article 217(1) appointment: by the President by warrant, after consultation with the Chief
  Justice of India, the Governor of the State and, in the case of a puisne judge, the Chief Justice
  of that High Court.
- The collegium for High Court appointments is the Chief Justice of India and the two senior most
  puisne judges of the Supreme Court, per Special Reference No. 1 of 1998, (1998) 7 SCC 739.
- Article 222: transfer of a judge from one High Court to another, on the President's order after
  consultation with the Chief Justice of India; the judge receives compensatory allowance.
- Article 224: additional and acting judges. Article 224A: a retired High Court judge may be
  requested to sit again, with the consent of the President.
- Article 225: jurisdiction of existing High Courts continues. Article 226: writs for fundamental
  rights and for any other purpose. Article 227: superintendence over all courts and tribunals in
  the State's territory. Article 228: transfer of a case involving a substantial question of law
  as to the interpretation of the Constitution.
- Article 233: district judges appointed by the Governor in consultation with the High Court.
  Article 235: control over the subordinate judiciary vests in the High Court. Articles 234, 236
  and 237 complete the set.
- High Court of Madhya Pradesh: established on 2 January 1936 as the Nagpur High Court under the
  Government of India Act, 1935; principal seat moved to Jabalpur on 1 November 1956 under the
  States Reorganisation Act, 1956; benches at Indore and Gwalior made permanent by presidential
  notification dated 28 November 1968 under section 51(2) of that Act; sanctioned strength 53
  judges, being 40 permanent and 13 additional; 38 in position and 15 vacancies in 2026.
- A High Court judge's salary and allowances are charged on the Consolidated Fund of the State
  under Article 202(3), and are not voted.
- The retirement ages: High Court 62, Supreme Court 65. The three year gap is the reason elevation
  is used.
- Uttar Pradesh has the largest sanctioned High Court strength and Allahabad is the largest court;
  do not print a strength figure for any court without the court's own site or a Department of
  Justice statement as the source, because these numbers move.

=====================================================================
5. WHAT TO FIND THAT IS NOT IN THIS PROMPT
=====================================================================

- The five writs, each with one case that shows what it does, and the difference between Article
  226 and Article 32 stated in one line with the authority for it.
- The ordinary appellate and original side of a High Court: first appeals, second appeals, writ
  petitions, criminal appeals, and the Letters Patent tradition in the three Presidency courts.
- The 1861 High Courts Act, and the three Presidency courts it merged.
- The subordinate judiciary's ladder: district judge, additional district judge, civil judge,
  judicial magistrate, and the examination route by which a lawyer becomes a judge.
- The All India Judicial Service proposal, with its Article and the reason it has not been created.
- Lok Adalats under the Legal Services Authorities Act, 1987, Gram Nyayalayas under the Gram
  Nyayalayas Act, 2008, and the National Judicial Data Grid.
- The five statutory courts and tribunals that a student confuses with the High Court: the
  District Court, the Consumer Commission, the State Administrative Tribunal, the Family Court and
  the Commercial Court, each with its Act.
- Current affairs in two windows: the COVID e-filing and virtual court expansion, the 2021 tribunal
  litigation, the 2023 criminal law overhaul's effect on High Court dockets, and in window B the
  High Court vacancy statements, any judgment on the collegium's timelines, and the 2025 to 2026
  transfer decisions that were reported.
- One Madhya Pradesh case decided by the High Court of Madhya Pradesh that a student should know.

=====================================================================
6. THE CHECK YOU DO BEFORE YOU RETURN
=====================================================================

Run this list and fix what fails. Return only after it passes.

1. Thirteen sections, with the names in section 3, none empty.
2. Every block has the fields its type requires, on one line each.
3. Every FACT contains a digit in the CLAIM.
4. Every DATE is YYYY, YYYY-MM or YYYY-MM-DD, between 1600 and 2027.
5. Every CURRENT has WINDOW A or WINDOW B.
6. Every MP block has a SLOT from MP-1 to MP-8.
7. Every block has a HOME naming a station from section 2.
8. No two blocks say the same thing.
9. No em dash, no en dash, anywhere.
10. No coaching name, channel name or topper's name anywhere.
11. Every unverified block is marked CONFIDENCE: medium and says "to verify" in the CLAIM.
12. The count of blocks by type in section 1 matches the blocks you actually wrote.

Return the whole file. A chat summary instead of the file is a failed answer.
```

---

## What we do with the answer

1. Save it as `polity/research/PACK-01/parts/part-15.md`.
2. Run the two instruments, `tools/ingest_research.py` on the served branch and `polity/research/check_pack.py` on the audit branch.
3. File every block by its HOME line, and send back any block whose HOME names a station that does not exist or whose claim is larger than its source.

The prompt above is written so that a returned file passes those two instruments without a conversation. If a returned file fails, the failure is in the prompt and we fix the prompt, not the answer.
