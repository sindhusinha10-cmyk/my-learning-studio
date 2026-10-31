# Ruling on the handwritten, resource and current affairs audit 01, and the visual first handover

**Planner, 31 October 2026. Ruling on `polity/audit/HANDWRITTEN-RESOURCE-CURRENT-AFFAIRS-AUDIT-01/`, read at auditor commit `f2c152997b9b0d8b11fb9071a469113696181083`, on branch `arena/861081c9-mp`.**
**This ruling is written against planner commit `339741e`. Nothing was merged. Nothing in the auditor's packet was edited.**
**Eight rulings, in the order they were asked for. Each carries its own verification, because an approval that only says yes is not a ruling.**

## 0. How this was verified, and what I re-measured myself

**The packet was read whole.** File 13 in detail, and Files 00 to 09 and 11 for the decisions I am asked to confirm.

**Seven of its claims were re-measured by me rather than accepted:**

| Claim | My check | Result |
|---|---|---|
| Display 24's five stations all exceed 650 words | `station_words` and a per station count on `25-regulatory-quasi-judicial.html` at `ed371fa` | **667, 694, 710, 712, 717. All five over.** 5 stations, 3,419 station words, **3 figures** |
| Display 12 is the Union Legislature | `13-union-legislature.html` | **16 stations, 5,370 page words, 335 a station, 12 figures** |
| Chapter 17 contradicts the Manipur record | `18-emergency.html` at `ed371fa` | **`s17-12` exists and says the question of Article 356 was not seriously raised for a state. "Manipur" appears 0 times on the page.** The contradiction is real |
| The Manipur fact itself | MHA notification of 13 February 2025, reported the same day | **President's Rule under Article 356, assembly in suspended animation, four days after the Chief Minister resigned.** The fact is sound |
| The Pandey file is not Pandey | opened the 550 page PDF | **0 hits for "Pandey" in the first 60 pages, 0 Devanagari codepoints, the text layer is legacy encoded Hindi that extracts as mojibake, and page 1 reads as a Hindi Constitution title.** The finding is correct and stronger than stated |
| The Kalam files and licence | `sha256sum` on both branches | **the four files are byte identical on the planner at `339741e` and the implementor at `ed371fa`.** The transfer is already provable |
| The gates that R3 closed | ran eleven of them unpiped at `ed371fa` | **markers 0, numbering 0, render 1 (325 figures at the column), figures 0, plates 1 with 14 resolved, units 0, keys 0, `--strict --since` 0, annot 0, images 0, fonts 0** |

**One correction the auditor could not have made, and it runs through this whole ruling: the floor is measured at the page's own column, not at 980.** See ruling 4.

---

## 1. Ruling 1. Visual first from Wave 1A onward: approved, with six conditions

**Approved.** The method is the one the publisher has asked for repeatedly: facts move into a visual, a table, a flow, a map or a ruling chain, prose keeps the argument, and **no fact is deleted to shorten a page.**

**The six conditions, and each closes a hole the contract leaves open:**

1. **The prose that leaves is inventoried before it leaves.** File 13 section 4.1 already says this. I make it a gate: **a station may not lose a sentence until its fact rows carry a destination**, and the return prints station words before and after plus the destination table. **This is the rule that keeps "no information lost" true** while the prose shrinks.
2. **Every fact on a plate stays readable as text inside the same figure.** The self containment standard already binds it. In visual first this is where the book will fail first, because a plate that replaces a paragraph is exactly the plate that tempts a reader to need another source.
3. **A new plate is drawn on the column the page gives, never on a 980 canvas.** This is ruling 4 and it is not negotiable. **A plate built on 980 is built wrong once and then twice.**
4. **The plate layer changes before the first new plate, and the existing 325 are fixed later.** The re-base applies to new plates from H2. The 325 are R8F, unchanged in place and order.
5. **The allowance ledger stays at 93.** A new plate that trips a structural check **retires a line**, and the report names the plate it paid with. Visual first is a production method, **not an amnesty**.
6. **Prose keeps five kinds of sentence, and the audit lists them correctly:** thesis, mechanism that cannot be drawn, exception or limit, consequence, and exam use. **I add a sixth that must never be cut: the gloss.** A term in brackets, a place placed, a person introduced, an abbreviation expanded. **Understanding may not depend on the internet, so the gloss survives even when the prose is cut to a line.**

**One thing I refuse to let the method become.** Visual first may not convert a station into a picture and call the picture the explanation. **The test stays the publisher's own: a reader with the page and nothing else can answer a question on the station.**

## 2. Ruling 2. Display 24 as Pilot A: approved

**Approved, and the chapter is the right choice for a reason the packet states and I confirm: it is the worst served page in the book for this method.** Five stations, every one over 650, and **three figures for five stations at 710 words each.**

**Measured, so the pilot has a baseline it must beat:**

| | Now | After the pilot |
|---|---:|---:|
| Stations | **5** | **7 or more** |
| Station words | **3,419** | no station over 650 |
| Worst station | **717**, `s24-5` | 650 or under |
| Figures | **3** | 3 proof plates plus what the chapter needs |

**Conditions:**

1. **The station id hole is closed in the same return.** The page carries `s24-0`, `s24-1`, `s24-2`, `s24-3` and `s24-5`. **`s24-4` does not exist.** A renumber to seven stations must print the old to new table and leave no hole, and the numbering gate must stay green.
2. **Plate 3, the digital regulation map, may not be drawn until the official source is opened.** The audit says so and it is right: the Data Protection Board's existence, the intermediary grievance route and the gaming authority are all **current**, and a current fact drawn from a summary is the one error this book cannot recover from. **If the source is not open when the return is made, Plate 3 is deferred by name and the reason is printed.**
3. **Plate 1 and Plate 2 are anatomy and route plates**, so they carry no current fact and may be drawn first. **The order is Plate 1, Plate 2, then Plate 3 if its source is open.**
4. **The representation map is required** at `polity/work/25/VISUAL-PILOT-REPRESENTATION-MAP.csv`, one row per fact, with old location, source and new destination, and the allowed destinations are exactly the five the contract names.
5. **The display number and the file name are printed together on every artefact.** Display 24 is `25-regulatory-quasi-judicial.html`. **The elite row bug of R3 was exactly this confusion**, and it cost four files and a round.

## 3. Ruling 3. Display 12 as Pilot B: approved

**Approved.** Display 12 is `13-union-legislature.html`, **16 stations, 335 words a station, 12 figures.** It is not an overloaded chapter; it is the chapter where **a room plate is the right carrier and the book does not have one.**

**Measured baseline:** 16 stations, 5,370 page words, 335 a station, 12 figures, **and not one of them is a room.**

**Conditions:**

1. **The Deputy Speaker vacancy is added at the officers home and sourced to House records**, marked `to verify` with the date until the record is opened. **This is CA-09 of the audit, and it is a fact about the present House, so it obeys the current affairs rules and not the historical ones.**
2. **The room plate shows the three things a room plate must show**, per File 13 section 4.3: where each actor sits, the order business moves, and **the document that leaves the room.** A room plate without the outgoing document is a seating chart.
3. **Where a Bill can be referred to a committee is drawn, not mentioned.** That point is the one candidates lose marks on, and it is a position in a flow, so it belongs on the plate.

## 4. Ruling 4. The five information fields: approved as a floor, and one number corrected

**Approved, as a floor and not a substitute.** The five fields are good, they are checkable, and they are the five a reader needs:

1. **WHAT is happening.**
2. **WHO acts, decides or is affected.**
3. **WHAT IT PRODUCED.**
4. **THE NUMBER, date or legal instrument.**
5. **WHY IT MATTERS HERE.**

**They are additive to the ten that already bind** in `IMAGE-AND-SVG-POLICY-01.md` section 3: the station, the facts with sources, what the reader could not see before, the words in the key, the caption, the struck through value, the context line, the smallest label size, the declaration, and the State case. **A plate must answer both lists. Where they overlap, the stricter line wins.**

**The room plate's three extra fields and the struggle plate's five extra fields are approved as written**, and they are the reason the room and struggle plates are worth building at all.

### The correction, and it is the one that matters

**File 13 section 4.6 says: no SVG text may render below 11 px at 980 px width. The number is right. The denominator is wrong, and I have measured it.**

**The page gives 739.0px, not 980.** With the type measured against the canvas the page actually gives:

| | |
|---|---:|
| Figures below 11.00px at the column | **325 of 392** |
| Text runs below it | **9,769 of 10,593** |
| Figures below it measured against their own units | 71 |

**So the rule reads: no SVG text may render below 11.00 px at the page's own column, which is 739.0 px on this build and 697.2 px inside a byhand block. A plate drawn on a 980 canvas is a plate that fails.**

**This binds every plate the pilots build**, and it is the reason condition 3 of ruling 1 exists.

**Two more of section 4.6's rules are approved as they stand:** colour is never the only carrier of meaning, and **a figure keeps one station plus figure slug identity with the generator call recorded.**

## 5. Ruling 5. The H0 to H6 handover: approved, with three amendments

**Approved in shape.** Seven handovers, each with a named artefact, a named authority, and a stop. **H0 is complete: this file is its artefact.**

**Amendment 1, the stale sha. H1 names "auditor verdict on fee R3 `b6328a9`", and R3 has moved twice since.** R3 was closed by the implementor at **`3e25bbb`** and the implementor head is now **`ed371fa`**. **H1 must name a verdict on `ed371fa` or later.** My own acceptance of R3 is in `RULINGS-R4-01.md` and it does not replace the auditor's verdict, which is independent by design.

**Amendment 2, the two rounds the contract does not carry.** The handover sequence ends at H6, "release candidate measurement". **That is R13 in the plan, and the renaming must be explicit so two names do not grow for one thing.** H6 = R13, and **H6 may not pass while R8F is open**, because R8F is the round that decides whether the book can be read.

**Amendment 3, the wave to round map, so one book does not run on two numbering systems:**

| The contract's wave | The plan's round | Note |
|---|---|---|
| Wave 0, truth repair and manifests | **R9.0**, the first step inside R9 | not a round of its own, so it cannot slip separately |
| Wave 1A, current affairs placement | **R9 and R10, joined** | one commit each, both before R5 |
| Wave 1B, the handwritten proof | **R4** | **the English proof is already built and accepted; the Hindi proof is what is owed** |
| Wave 2 | **R5** | |
| Wave 3 | **R6** | |
| Wave 4 | **R7** | depends on R-36 |
| Wave 5 | **R8 plus R8F**, and R8 last | the 325 figure floor is R8F, placed before R8 |
| H6 | **R13** | the press audit |

**One ordering change the visual contract forces, and I accept it:** the chapter visual batches V1 to V5 **replace R8's plate programme.** R8 keeps only the residual backfill, chapter 01's surgery, and **the image deletion commit last**. **File 13 section 1 says Wave 5 becomes residual, and that is the correct reading of my own R8.**

## 6. Ruling 6. The decisions in Files 00 to 09: confirmed, with two raised

**Each decision, one line, and what I add where I add something.**

| # | Decision | Verdict |
|---|---|---|
| **D1** | freeze the meaning of a handwritten answer: a BY HAND card is a drill, a facsimile page is a full answer | **Confirmed.** Chapter 28 alone may call a page a handwritten model answer |
| **D2** | the shelf identity record is wrong: the Pandey file is not Pandey | **Confirmed, and raised.** I opened the file: **550 pages, 0 hits for "Pandey", 0 Devanagari codepoints, legacy encoding.** So it is not only misnamed, **it is unextractable.** `SHELF.md` is corrected, no block cites it as Pandey, it is used for **page images only**, and a lawful current copy becomes **acquisition gap R-43** |
| **D3** | windows: A is 1 January 2020 to 31 December 2023, B is 1 January 2024 to the as-of date | **Confirmed.** The digest may not be the only home of a doctrine or a statute. **My own register's `cutoff` column means the press date, which is a different field from the window; the register gains a `window` column derived from the date, never hand set** |
| **D4** | chapter 17 contradicts the Manipur record | **Confirmed as P0.** The sentence *"the question of Article 356 was not seriously raised for a state"* is **deleted, not softened.** The fact lives at `s17-6` and `s17-7`, sourced to the MHA notification of 13 February 2025, and the digest row links to it |
| **D5** | build R4 before scaling models | **Confirmed.** The English proof exists and I accepted it in `RULINGS-R4-01.md`. **The Hindi proof is the live gate.** The 1935 model's 250 word label against a 448 word body is repaired in the same return |
| **D6** | two research contracts: a LINK block, and status, commencement and review fields | **Confirmed.** The fields are named in ruling 8 |
| **D7** | production authority in order | **Confirmed.** R3 is closed at my end. **No R5 to R8 work is authorised by this audit and none is authorised by this ruling** |
| **File 02** | OCR: Basu 248 complete, Vision 98 complete in the audit workspace, **Basu 513 sampled only** | **Confirmed.** Vision 98 must be **committed under `polity/research/sources/ocr/`**, because an OCR corpus in a workspace is not a corpus. Basu 513 is **not** complete and must not be reported as complete |
| **File 11** | handwriting will not OCR usefully, and the Hindi file is legacy encoded | **Confirmed by my own read.** The two handwritten volumes are excluded with the reason, and **my own `ocr_shelf.py` would waste 160 minutes on them; it will not be pointed at them** |
| **File 09** | Wave 0 closes false claims, then instruments, then placement and R4 in parallel gated streams | **Confirmed**, mapped in ruling 5 |

**Two things I raise that the packet leaves open:**

1. **The register I seeded has 163 rows and 122 of them are `to verify`.** Under D3 and CA-01, **every one of the 122 now needs a review cycle as well as a source**, and an expired high volatility row must fail the checker. **That is a 122 row obligation, and it is stated here so it is counted before it is started.**
2. **`check_current_affairs.py` and `check_links.py` are one tool each, not one tool.** File 09 Wave 1A lists them separately and it is right: a current block has a date and a review date, a link has a target and a reason. **Two gates, two acceptance tests, and neither may pass by counting.**

## 7. Ruling 7. The Kalam and licence files, named exactly

**Four files, from `polity/assets/fonts/` on the planner at `339741e`, to the same path on `arena/fee670f7-mp`. All four, or the licence does not travel.**

| File | Bytes | sha256 |
|---|---:|---|
| `kalam-latin-400-normal.woff2` | 22,336 | `954410601a823f37e219f7930b7446f86afa15621326a7078d56fb9c910135cb` |
| `kalam-devanagari-400-normal.woff2` | 109,320 | `b79d6614aac600d3bf950ae2d6924f72725366d9b5cfb8e9ff88dbc5152044c0` |
| `OFL.txt` | 4,541 | `b2028be7f17101212ece61b1204058e720514dadfec4d271c54503619a51fcf3` |
| `README.md` | 1,743 | `e2a14bd306359e7fd4f0426fdef36a5e229816714850ee48fb86377e6886fc85` |

**Family:** Kalam Regular 2.001, Indian Type Foundry, copyright 2014. **Licence:** SIL Open Font License 1.1, **no Reserved Font Name declared**, so the files ship whole and the only obligation is that `OFL.txt` travels with them.

**State of the transfer, measured: it is already done.** The four files are byte identical on both branches at `ed371fa`, and `check_fonts.py` exits 0 there. **So this ruling does not ask for a transfer. It fixes the addresses and the hashes, so that any later reader can prove the face in the book is the face that was ruled.** A round that changes a font file must re-print this table.

## 8. Ruling 8. The research fields approved for current affairs and for links

**Exact lists. A block missing one field is not a block, and the checker fails it. These are the fields, not a description of fields.**

### 8.1 A current affairs block, 17 fields

| Field | Rule |
|---|---|
| `ID` | `CA-nnnn`, from `CA-REGISTER-01.tsv`, never reused |
| `DATE` | `YYYY-MM-DD`, `YYYY-MM` where the day is not the point, or `YYYY` |
| `WINDOW` | **derived from DATE**, `A` for 2020 to 2023, `B` for 2024 to press. **Never hand set** |
| `KIND` | judgment, statute, amendment, rule, notification, commission, election, scheme, institution, report, agreement |
| `INSTRUMENT` | the Act number, the Article, the rule, or the judgment and its paragraph |
| `SUBJECT_HOME` | **the primary station id that teaches it**, and it must exist |
| `SECONDARY_HOMES` | zero or more station ids, comma separated |
| `DIGEST_HOME` | **Appendix A only**, `sA-0` to `sA-2`. A digest row is a pointer, never a home |
| `OLDER_CONTEXT_LINK` | one `L-nnnn`, and a current block without an older link is allowed only with the word `none` |
| `CROSS_SUBJECT` | from GS-I history, GS-I geography, GS-II polity, GS-III economy, GS-III environment, GS-IV ethics |
| `STATUS` | `held`, `stayed`, `referred`, **`bill`**, `repealed`, `in force`, `not commenced` |
| `COMMENCED` | the commencement date, or `not commenced`, or `n.a.` |
| `AS_OF` | the date the block was last checked |
| `REVIEW_BY` | **required, and the cycle follows the volatility**: a person in office 90 days, a Bill or a pending reference 120 days, a judgment or a statute 365 days |
| `SOURCE` | the opened source, with page or paragraph, or `to verify: what to open` |
| `WHY_IT_CHANGES` | one sentence on how the reading of the station changes. **A block without it is deleted, not fixed** |
| `LATER_STATUS` | required for a judgment: followed, distinguished, overruled, or `unchanged` |

**Three language rules the audit asks for and I confirm:** **a Bill uses Bill language and never held language; a referred question is never printed as decided; and a commission count carries the date of the count.**

### 8.2 A link block, 12 fields

| Field | Rule |
|---|---|
| `ID` | `L-nnnn` |
| `FROM` | chapter and station, resolved |
| `TO` | chapter and station, and **the target must exist or `check_links` fails** |
| `RELATION` | **eight values and no more**: origin, doctrine, institution, data, federal, procedure, consequence, comparison |
| `OLDER_CONTEXT` | the older event or text that makes the link true |
| `CLAIM` | **one sentence**, 25 to 40 words, saying what the connection is. **A bare see also is not a link** |
| `EXAM_USE` | the paper and the use, for example GS2 polity or GS4 ethics |
| `SOURCE` | an opened source or `to verify` |
| `STATUS` | held, changed, doubtful |
| `AS_OF` | the date checked |
| `REVIEW_BY` | 365 days for a doctrine link, 120 days where the link depends on a current fact |
| `RESTATED_IN` | **the paragraph that restates the thing itself.** A link that points at a fact the reader cannot see on the page is not a link, it is a footnote |

**One mechanical rule from the audit that I adopt as mine:** **the return link is generated by the build, never hand maintained.** A hand maintained pair drifts, and the first place it drifts is the place nobody looks.

## 9. What this ruling changes in the planner documents, and who applies it

**I apply these, not the implementor, and they are applied next on `arena/edcf8c4f-mp`:**

| Document | Change |
|---|---|
| `IMAGE-AND-SVG-POLICY-01.md` | the five information fields adopted as a floor beside the ten, and the floor reworded to the page's own column |
| `PLATE-CONTEXT-STANDARD-01.md` | the five fields added to the declaration, so `check_plate_context` tests them |
| `MASTER-PLAN-COMPLETION-01.md` | the wave to round map of ruling 5, V1 to V5 replacing R8's plate programme, and R8 reworded to residual plus surgery plus the deletion |
| `R9-R11-WORK-ORDER.md` | one LINK block contract and one current affairs block contract, both from ruling 8, and the two gates named separately |
| `CA-REGISTER-01.tsv` | a `window` column derived from the date, and the Manipur row added at `s17-6` and `s17-7` |
| `SHELF.md` | the Pandey row corrected, and the file marked page images only |
| `LIVE-INDEX.md` | this ruling listed with the other rulings |

**None of those is written in this commit. This commit is the ruling alone, because the publisher asked for one file, and a ruling that arrives with six edits cannot be read on its own.**

## 10. What is refused, and what is deferred

**Refused, three things:**

1. **A 980 canvas.** The floor is at the column. No pilot, plate or checker may use 980 as the denominator.
2. **A digest as the only home of a doctrine or a statute.** Appendix A points; it never teaches.
3. **A completion claim from a screenshot or a word count.** The audit says a screenshot alone does not prove information transfer, and a word count alone does not prove clarity. **Marks are made by the gates, and the return's ten evidence items are the only evidence.**

**Deferred, three things, each with its round:**

1. **The 325 figures below the floor: R8F**, before R8 and after R12.
2. **The 122 `to verify` rows in the current affairs register: R9**, each with a source or a review cycle, and the count printed.
3. **The Hindi facsimile proof: R4's remainder**, and it blocks R5, not the pilots.

## 11. The H1 transmittal, complete, so it can be sent as it stands

**File 13 section 3 asks H1 to name five items. Here they are.**

1. **Planner ruling file and commit:** `polity/blueprints/RULINGS-HANDWRITTEN-RESOURCE-CURRENT-01.md`, at the commit this file is in. The hash is returned beside it in the reply, because a hash written inside the file it hashes is stale on the next line.
2. **Auditor verdict:** still owed, and it must name **`ed371fa` or later**, not `b6328a9`. My own R3 acceptance is in `RULINGS-R4-01.md` and does not replace it.
3. **Kalam files:** the four in ruling 7, with bytes and sha256, already byte identical on both branches.
4. **Research fields:** the 17 for current affairs and the 12 for links, in ruling 8.
5. **First return scope and stop point:** File 13 section 7 Return 1, **with one amendment.** Return 1 as written carries three jobs: correct chapter 17, build the current affairs and link checkers, and extend the render checker. **I split it: chapter 17's P0 correction and the two checkers are Return 1. The render checker extension is not in it**, because `check_render` already measures at the column and needs no extension for this. **Return 1 stops after the checkers' broken fixture proof, and the visual pilot does not begin in the same return.**

## 12. The one paragraph

**The packet is careful, it measures what it claims, and its worst finding is correct: the book prints a sentence about Article 356 that the record contradicts, and the shelf calls a legacy encoded Hindi Constitution by a dead author's name. Both are fixed by the evidence in this file rather than by opinion. The method it proposes is approved because it is the method the publisher has been asking for since the first page, and it is approved with the one correction that its own floor was measuring the wrong canvas, which is the same error my own plan carried until last night.**
