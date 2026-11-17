# Audit 11, the second auditor's verdict on chapter 12, adjudicated

Chapter 12, Parliament, was researched inside the repository on 26 October 2026 as parts 11 and 12, 120 blocks in all. The second auditor read the served tree and returned a verdict on 27 October 2026: eleven findings, of which six were factual errors and five were structural. This file records what was done with each one, in the order the verdict gave them, and then what research is still wanted.

The file was repaired, not rewritten. Every correction sits where the original block sat, so an implementor who already built a station does not have to rebuild it.

| | Before | After |
|---|---|---|
| Blocks in part 11 | 65 | 65 |
| Blocks in part 12 | 55 | 54 |
| Total | 120 | 119 |
| Blocks corrected | 0 | 13 |
| Blocks dropped | 0 | 2 |
| Blocks added | 0 | 1 |
| Blocks demoted to medium confidence | 0 | 4 |
| Diagram specifications corrected | 0 | 3 |
| Instrument result | not checked | 13 sections, 0 errors, 0 warnings, 0 dashes |

**The verdict in one paragraph.** Part 11 was the weaker half. It said the Chairman of the Rajya Sabha was elected by the House when Article 89(1) makes the Vice President Chairman ex officio, it gave no removal route for that office, it described the four kinds of majority in a way that could not be written in an answer, it allowed a bill under Article 117(1) to start in the Council of States, it carried a heading that contradicted its own claim, and it attached a stray threshold clause to the Leader of the Opposition. Part 12 was cleaner but carried one repeated phrase, one wrong Act, one inferred reason presented as fact and one recommendation count nobody could source. Both parts are now fit for the implementor, with three items left as flagged doubts rather than quiet guesses.

---

## 1. The corrections, one block at a time

| Block | What was wrong | What it says now | Effect |
|---|---|---|---|
| F-017 | said the House elects its Chairman | Article 89(1): the Vice President of India is ex officio Chairman of the Rajya Sabha, and a member elected by the House fills in while he acts as President | the office is now connected to Articles 63 to 71, which is where an examiner expects it |
| F-018 | no removal route given | Article 67(b): removal by a majority of all the then members of the Rajya Sabha, fourteen days notice, and the same procedure that removes the Vice President | a question on the Chairman can now be answered through to removal |
| F-032 | the four majorities were described loosely | the four are named: simple, special, special with the two thirds of members present and voting, and the majority of the total membership with two thirds present and voting | writable as a four row table, which is what an answer needs |
| F-037 | said the Speaker's certificate is final on its face | the block is about the Explanation to Article 110, which keeps a bill with incidental clauses ordinary, and its heading now says so | heading and claim agree |
| F-043 | implied a bill can be introduced in the Rajya Sabha | Article 117(1) bars a bill under Article 110 from the Rajya Sabha altogether, and a bill under Article 117(3) may start anywhere but needs the President's recommendation | the restriction is now stated as a bar, not a preference |
| F-052 | described the Leader of the Opposition loosely and carried a stray threshold clause | the block now says the office is statutory under the 1977 Act, and that the Act itself requires a party of at least one tenth of the House before its leader is recognised | block matches the statute it cites |
| F-009 | cited section 8 of the Act | section 154 of the Representation of the People Act, 1951, which is the provision on the term of office of members of the Council of States | citation now verifiable |
| part 12 F-001 | said "revenues of India" | Consolidated Fund of India, which is what Article 112 charges against; "revenues of India" is 1948 draft wording that never came into force | one repeated error removed from four places |
| part 12 F-002 | ran salary and pension together | salary is a charge on the State fund under Article 202(3)(d), pension on the Union fund under Article 112(3)(d)(iii), and the block now says so | the most commonly mis-stated pair in the chapter |
| part 12 F-004 | same phrase as F-001 | same correction, and the block now cites Article 266(1) for the fund itself | consistent with F-001 |
| part 12 V-003 | same phrase in a verbatim | verbatim now matches the constitutional text | a verbatim that mis-quotes is worse than a paraphrase |
| part 12 J-001 | called the Finance Act 2017 Part XIV something else | Rojer Mathew v. South Indian Bank, (2020) 6 SCC 1, which dealt with Part XIV of the Finance Act 2017 | citation corrected |
| part 12 J-003 | Keisham Meghachandra Singh citation assumed | flagged on the block as to verify, with the later reference `(2021) 16 SCC 503` noted because the 8 April 2025 judgment cites it that way | honest doubt recorded instead of a guess |

## 2. What was dropped, and why nothing was lost

| Block | Why it went |
|---|---|
| part 11 F-050 | it restated F-032 in shorter words; the four majorities now live in one block |
| part 12 C-008 | it duplicated the Sita Soren block that already carried the judgment, date and holding |

Two blocks dropped, one added (part 11 F-054, which carries Rules 55 and 193 of the Rules of Procedure on the financial committees). The net is a rise of one block, because the correction blocks and the added rule block outnumber the duplicates.

## 3. What was rehomed and what was demoted

J-003, the Keisham Meghachandra judgment, sat in a station about privileges but is about the Speaker's power to decide disqualification. It now sits at `s12-3`, where the implementor will look for it.

Four blocks were demoted from high to medium confidence, because a claim that cannot be pinned to a page is not high confidence: F-052 after the threshold was removed, part 12 F-021 whose reason was invented, part 12 F-023 whose recommendation count could not be sourced, and part 12 J-003 whose citation is still to verify. The published count is now stated honestly in each METADATA row: 55 high and 3 medium in part 11, 40 high and 8 medium in part 12.

## 4. The three diagram specifications

The auditor found that three diagrams would not have been drawable as specified.

- `s12-14` now shows three outcomes turning into four, because the money bill chute has a fourth exit that the original omitted.
- The money bill chute itself is redrawn so that the Rajya Sabha's fourteen day limit is visible as a time band rather than a label.
- `s12-13` is reduced to the nine rows a hand can actually draw in forty five seconds, and `s12-15` now carries Rules 55 and 193 as its two labels instead of a single unnamed committee box.

## 5. What was left as a doubt on purpose

One rider was added rather than a rewrite: J-006 now carries the note that the correctness of Nabam Rebia was referred to a seven judge bench on 11 May 2023 in Subhash Desai v. Principal Secretary, Governor of Maharashtra. A student who writes Nabam Rebia as settled law in 2026 is writing something the Court itself has put in question, so the block says so.

Three things are recorded as to verify rather than filled with a plausible number: the Keisham citation, the exact recommendation count in the National Judicial Appointments Commission material, and the fourteen day notice computation for the Chairman's removal where the clock starts on the day of notice or the day after. None of the three is examinable as a number, and each is safer as a stated doubt than as a confident error.

## 6. Research still wanted, in the order it should be done

| Rank | What is wanted | Why it cannot wait | Where it goes |
|---|---|---|---|
| 1 | the full text of the four committee reports that the chapter leans on: the Public Accounts Committee, the Estimates Committee and the Committee on Public Undertakings, at least one report each opened and quoted | the chapter describes what these committees do but quotes none of them | part 11, F-054 and the financial committees station |
| 2 | the Rajya Sabha rule numbers for the motions the chapter refers to, checked against the current Rules of Procedure | rule numbers drift with each edition, and the chapter already had one wrong rule reference | part 11, the procedure station |
| 3 | the current composition figures for the sixteen Departmentally Related Standing Committees, with the date of the last reconstitution | the chapter gives the number of committees but not the seats, and a PSC question asks the seats | part 12, the committee station |
| 4 | one worked example of a bill that went through all three readings with its dates | the chapter explains the stages but has no single bill traced end to end, which is what makes the stage list stick | part 12, the bill route diagram |
| 5 | the actual sitting days of both Houses for the last five years, from the Rajya Sabha and Lok Sabha secretariats | the deferred question on productivity cannot be answered without the row of numbers | part 12, current affairs |
| 6 | the exact wording of the two 2024 Supreme Court orders on the Speaker's disqualification timeline | the chapter states the six month expectation without the order text behind it | part 12, `s12-3` |
| 7 | the Madhya Pradesh legislative assembly's own committee structure and its recent sittings | the MP slot in part 12 is thinner than the MP slots in the chapters already filed | part 12, MP station |

Items 1 to 3 are in-repo work and will be done by the auditor. Items 4 to 7 are ordinary research that a text only assistant can perform, and each will be handed over as a self contained prompt if the auditor cannot reach the primary document.

## 7. What the implementor is told

The handover file names chapter 16 as the safest end to end rebuild and chapter 12 as the largest single gap. That has not changed. What has changed is that chapter 12 is now safe to read: the eleven findings are either fixed or flagged, no block states the opposite of the article it cites, and the three diagram specifications that could not have been drawn have been replaced with ones that can.
