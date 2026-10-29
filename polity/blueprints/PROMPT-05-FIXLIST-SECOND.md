# Fix list, second round: seven pages, fourteen corrections, one sweep

**For.** the implementor on `arena/fee670f7-mp`.
**Basis.** `AUDIT-CH07-01.md`, `AUDIT-CH15-01.md`, `AUDIT-CH20-01.md`, `AUDIT-CH23-01.md`, `AUDIT-CH17-CH19-CH24-01.md`, plus the chapter 09 and 06 round if it is not yet done. My branch at `d7b4ccc`.
**Rule.** Fourteen corrections and one sweep. No chapter is rebuilt. If a correction cannot be made without changing a fact not named here, write "to verify" and leave the sentence as it is.

---

## 1. Chapter 07, `07-union-and-territories.html`

**Station `s6-2`.** "Every state created since 1950 has been created this way" becomes "every state except Sikkim", with one clause: Sikkim came in by the **Thirty-sixth Amendment, 1975**, because it was outside India and not carved out of Indian territory. Change "the route Sikkim took in 1975" from an admission under Article 2 to the amendment route.

**Station `s6-4`.** "Sikkim was an associate state in 1972 and a full state in 1975" becomes: an associate State by the **Thirty-fifth Amendment of 1974**, which inserted **Article 2A** and a **Tenth Schedule**; a full State by the **Thirty-sixth Amendment of 1975**, in force **26 April 1975**, which repealed both and inserted Article 371F. Add one clause: **that Tenth Schedule is not the anti-defection Tenth Schedule of 1985.**

**Station `s6-3`, Fig 4's caption.** "Only three of the four squares are ever used" either names the fourth, which is acquisition under Article 1(3)(c), or loses the sentence.

## 2. Chapter 15, `15-state-legislature.html`

**Station `s14-4`.** "must make the oath before a person authorised by the Election Commission" becomes "before the Governor, or a person appointed by him, under **Article 188**". The Election Commission stays where it belongs, in the **Article 192** opinion on disqualification.

**Station `s14-1`.** "its six Tuensang seats" becomes: **six** under section 11 of the State of Nagaland Act 1962, raised to **twelve** and the House to **fifty two** by the Legislative Assembly of Nagaland (Change in Representation) Act **1968**, for the period in **Article 371A(2)**.

## 3. Chapter 17, `17-high-courts.html`

**Station `s16-6`.** One count for the safeguards. The heading says ten, the prose says four carry the weight, the table sentence says the table "sets out the nine". Make the heading, the sentence and the table agree, and if the table has nine rows the heading says nine.

**Station `s16-1`.** "three serve more than one State" becomes "three serve more than one State or territory, on two different articles", and the **Jammu and Kashmir and Ladakh High Court** is named as the **Article 231** territories case, not as a two-State court.

## 4. Chapter 19, `19-centre-state-relations.html`

**Station `s18-2`.** Count the **State List** as it stands in the amended Seventh Schedule and print that number with the date of the reading. The page's arithmetic gives **59**, not 60, because **entry 55 was in the original Schedule** and the Forty-second Amendment of 1976 inserted only the words about radio and television into it; the 101st omitted the entry. **Do not reconstruct the count from deletions**: one secondary source also says entry 62 went in 2016, which would make 58. Delete the sentence "which had been put there in 1976 and was therefore never part of the 66".

**Stations `s18-13` and `s18-19`.** The sixteenth Commission has two dates in the chapter, **17 November 2025** and **1 February 2026**. Label them: submitted, and laid before Parliament.

## 5. Chapter 20, `20-inter-state-relations.html`

**Add one station, after `s19-2`, for the Goods and Services Tax Council.** Article **279A**, inserted by the **One Hundred and First Amendment, 2016**; the Union Finance Minister as chair; the Union's vote at **one third** of the votes cast and the **three fourths** threshold for a decision; and **Union of India v. Mohit Minerals, 19 May 2022**, holding that the recommendations do not bind the legislatures. The station must say that the Council is the one body in the Constitution whose decisions both levels of government act on and neither is bound by in law. Every number is to verify against the amended article before print.

**Station `s19-4`.** Mark the Central Zonal Council meeting of **24 June 2025** to verify.

## 6. Chapter 23, `23-constitutional-bodies.html`

**Station `s22-3`.** Delete "Article 316(1A) fixes the strength of the Union commission at a chairman and not more than 10 members". Replace with: **Article 316(1A) is the acting Chairman provision** of the Fifteenth Amendment 1963; **the Constitution fixes no number**, and **Article 318** leaves the strength and the conditions of service to regulations; and **as nearly as may be one half of the members must have held office for at least ten years** under the Government of India or a State. That last rule is examined and the chapter does not carry it.

**Station `s22-5`'s heading.** "fifteen of them" becomes **sixteen**, with the date of constitution, **31 December 2023**, and the report of **February 2026**.

**Station `s22-2`.** Add the **CEC and Other Election Commissioners (Appointment, Conditions of Service and Term of Office) Act, 2023**, its selection committee, and the status of the challenges, marked to verify.

## 7. Chapters 21, 22 and 24, small

- `21-local-government`, `s20-6`: the **Forest (Conservation) Amendment Act, 2023** needs a date of assent and one clause on what it changed, or the clause goes.
- `22-uts-scheduled-tribal-areas`, `s21-4`: date the count of **ten** Sixth Schedule councils. `s21-7`: mark Ladakh's two rounds of talks to verify.
- `24-non-constitutional-bodies`, `s23-12`: date "more than 275 reports" and "twenty two Commissions", because a twenty third may have been constituted.

## 8. The sweep, which is still owed and is now the whole of the remaining numbering work

`VERIFY-07` measured it. **Of 368 headings carrying a `data-num`, 301 carry a visible number and 280 disagree with their own page**, because the metadata was renumbered and the labels were not. **33 in-text cross references** use the old numbering.

One pass, one commit, all 29 pages:

1. Take the chapter number from the filename: `07` is 7, `13` is 13, and `01a`, `01b`, `01c` are 1, 2 and 3.
2. Set that number in the `data-num`, in the visible heading, in the contents panel, in the title block and running head, and in every cross reference of the form "at 12.9".
3. **Do not touch the anchors.** `s12-*`, `s4-*`, `s7b-*` are ids and stay as they are.
4. Run the check and paste the output: for every heading, the `data-num` chapter equals the visible chapter equals the page's chapter equals the contents entry for that anchor. **Zero mismatches, 368 headings, 33 cross references.**

## 9. The test for the fourteen corrections

Old text and new text for every station edited, and every numeral in the old text either survives or is named in a correction line with its reason. Then run the build, report the exit code and the remaining figure warnings, and report the station count of each file touched: **10** for chapter 07, **13** for 15, **17** for 17, **20 or 21** for 19, **6 or 7** for 20, **8 or 9** for 23, **8** for 21, **9** for 22 and **17** for 24.

## 10. What must not happen

- No em dash and no en dash in any file.
- No new fact outside this list, and no number printed without the provision it comes from.
- No station deleted, and no heading changed except the two this list names.
- Do not touch chapter 13, chapter 05, chapter 06, chapter 08 or chapter 12 in this round; they were corrected in the last one.
