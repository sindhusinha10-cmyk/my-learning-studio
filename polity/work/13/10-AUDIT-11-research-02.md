# Chapter 12 research, the second audit, recorded before it is used

Read on 28 October 2026 from `origin/arena/edcf8c4f-mp` at `b51ce2e`, file
`polity/audit/AUDIT-11-research-02-chapter-12.md`, fetched with the explicit refspec
`refs/heads/arena/edcf8c4f-mp:refs/remotes/origin/arena/edcf8c4f-mp`. The auditor branch is read, never
merged, and no production HTML has been taken from it. The block files themselves sit on that branch at
`polity/research/PACK-01/parts/part-11.md` and `part-12.md`; the two parts are the Parliament chapter,
which is `polity/book/src/13-union-legislature.html` in this tree, stations `s12-0` to `s12-12`.

This file is the record the user asked for. It is not a rewrite plan. Nothing in it licenses a guess.

## 1. The block arithmetic after the second audit

| | Before | After |
|---|---|---|
| Blocks in part 11 | 63 | 65 |
| Blocks in part 12 | 55 | 54 |
| Total | 118 | 119 |
| Corrected in place | 0 | 13 |
| Dropped | 0 | 2 |
| Added | 0 | 1 |
| Demoted to medium confidence | 0 | 4 |
| Diagram specifications corrected | 0 | 3 |

The published confidence counts are now stated per part rather than per chapter: part 11 carries 55 high
and 3 medium, part 12 carries 40 high and 8 medium.

## 2. The thirteen corrections, as the auditor states them

| Block | What was wrong | What it now says |
| --- | --- | --- |
| F-017 | the House was said to elect its Chairman | Article 89(1): the Vice-President is ex officio Chairman of the Rajya Sabha, and a member elected by the House fills in while he acts as President |
| F-018 | no removal route given | Article 67(b): removal by a majority of all the then members of the Rajya Sabha, fourteen days notice, the same procedure that removes the Vice-President |
| F-032 | the four majorities described loosely | simple, special, special with two thirds of members present and voting, and the majority of total membership with two thirds present and voting |
| F-037 | appropriation said not to be money material | an Appropriation Bill is a Money Bill, because Article 110(1)(a) to (c) covers taxes, borrowing, the Consolidated Fund and appropriation out of it |
| F-043 | implied a bill may be introduced in the Rajya Sabha | Article 117(1) bars a bill under Article 110 from the Rajya Sabha altogether, and a bill under Article 117(3) may start anywhere but needs the President's recommendation |
| F-052 | an invented one tenth threshold | the threshold is gone; only the text of Article 108 and the Practice and Procedure of Parliament citation remain |
| F-009 | cited section 8 of an Act | section 154 of the Representation of the People Act, 1951, the provision on corrupt practices |
| part 12 F-001 | "revenues of India" | Consolidated Fund of India, which is what Article 112 charges against |
| part 12 F-002 | salary and pension run together | salary charged on the State fund under Article 202(3)(d), pension on the Union fund under Article 112(3)(d)(iii) |
| part 12 F-004 | the same phrase as F-001 | corrected the same way, and now cites Article 266(1) for the fund itself |
| part 12 V-003 | the same phrase inside a verbatim | the verbatim now matches the constitutional text |
| part 12 J-001 | the Finance Act 2017 Part XIV case was misnamed | Rojer Mathew v. South Indian Bank, (2020) 6 SCC 1 |
| part 12 J-003 | the Keisham Meghachandra Singh citation was assumed | flagged on the block as to verify, with `(2021) 16 SCC 503` noted only because the 8 April 2025 judgment cites it that way |

## 3. Dropped, added, rehomed, demoted

- **Dropped, part 11 F-050:** it restated F-032 in shorter words, and the four majorities now live in one block.
- **Dropped, part 12 C-008:** it duplicated the Sita Soren block that already carried the judgment, the date and the holding.
- **Added, part 11 F-054:** Rules 55 and 193 of the Rules of Procedure, on the financial committees. This is the block that gives the devices diagram its last two tiles.
- **Rehomed, J-003:** the Keisham Meghachandra judgment sat in the privileges station but is about the Speaker's power to decide disqualification, and it now sits at `s12-3`.
- **Demoted to medium confidence:** F-052 after the threshold came out, part 12 F-021 whose reason was invented, part 12 F-023 whose recommendation count could not be sourced, and part 12 J-003 whose citation is still to verify.

## 4. The three diagram specifications, in the auditor's new words

- **`s12-13`, the committees matrix, nine rows.** Public Accounts, Estimates, Public Undertakings, a departmentally related standing committee, Business Advisory, Rules, Privileges, Subordinate Legislation and the joint committee on a bill. Columns: members, from which House, who chairs, what it examines, and one thing it changed or reported. The Privileges, Petitions, Government Assurances and Ethics rows stay unbuilt, because no worked outcome was sourced for any of them and nothing was read for Ethics.
- **`s12-14`, the legislative flow of a bill, four exits and not three.** The money bill chute is redrawn so that the Rajya Sabha's fourteen day limit is visible as a time band rather than a label.
- **`s12-15`, the devices in each House, a four by two tile.** Question hour, zero hour, adjournment motion, no confidence motion, censure motion, calling attention motion, half an hour discussion under Rule 55, and short duration discussion under Rule 193. Each tile carries three lines: what it needs, what it produces, what it cannot do.

## 5. Printing rules that follow from the audit

1. No high confidence marker on `F-052`, part 12 `F-021`, part 12 `F-023` or part 12 `J-003`.
2. The Keisham SCC citation is not to be printed until the auditor rules on it. `(2021) 16 SCC 503` is recorded in the research, not published.
3. `J-006` carries the rider that the correctness of Nabam Rebia was referred to a seven judge bench on 11 May 2023 in Subhash Desai v. Principal Secretary, Governor of Maharashtra. A reader who treats Nabam Rebia as settled law in 2026 is reading something the Court has itself put in question.
4. Three things stay as stated doubts and are never filled with a plausible number: the Keisham citation, the exact recommendation count in the National Judicial Appointments Commission material, and whether the fourteen day clock for the Chairman's removal starts on the day of notice or the day after.

## 6. What this does to the chapter in this tree

The Parliament chapter is `polity/book/src/13-union-legislature.html`, twelve stations, `s12-0` to
`s12-12`, nine figures, and no BY HAND block. The three stations the redrawn specifications belong to,
`s12-13`, `s12-14` and `s12-15`, **are not built yet**, so the redraws are incoming work and there is no
existing drawing to undo. The nearest built figures are `ch13-committees`, which carries the committees
matter, and `ch13-route`, which carries the bill route; both will be checked against the new text on the
day those stations are built, not before.

Checked against the built text this turn, and already correct, so left alone:

- the Chairman as Vice-President ex officio, which was the F-017 error and is right in s12-4;
- the four majorities, which s12-6 names as simple, effective, absolute and special, with the special
  form given in three parts, which is at least as careful as the corrected F-032;
- the money bill, which may be introduced only in the Lok Sabha and only by a minister, in s12-7;
- the phrase "revenues of India", which appears nowhere in the chapter;
- the one tenth figure, which appears only as the quorum under Article 100(3) and not as the invented
  threshold of F-052;
- section 8 of the Representation of the People Act, and the Keisham citation, neither of which the
  chapter prints.

Two gaps in the built chapter came from the audit's own corrections and were closed this turn:

- **s12-4** now gives the removal route for the Chairman under Article 67(b), with the majority of all
  the then members, the agreement of the Lok Sabha, the fourteen days notice, and the substitution
  under Article 91.
- **s12-7** now says that an Appropriation Bill is itself a money bill, under Article 110(1), which was
  the F-037 error stated positively.

## 7. What is still wanted, in the auditor's order

Items 1 to 3 are the auditor's own in-repo work and are not mine to do: the texts of the Public
Accounts, Estimates and Public Undertakings committee reports; the current Rajya Sabha rule numbers; and
the composition figures of the sixteen departmentally related standing committees. Items 4 to 7 are
research for a later pass: one bill traced end to end with dates, five years of sitting days, the exact
wording of the two 2024 orders on the Speaker's disqualification timeline, and the Madhya Pradesh
assembly's own committee structure.
