# 10. Copy ready prompts

## 1. Addressing rule

Repository: `sindhusinha10-cmyk/mp`.

Auditor branch: `arena/861081c9-mp`.
Link: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp

Planner branch: `arena/edcf8c4f-mp`.
Link: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2Fedcf8c4f-mp

Implementor branch: `arena/fee670f7-mp`.
Link: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2Ffee670f7-mp

Audit packet path:
`polity/audit/HANDWRITTEN-RESOURCE-CURRENT-AFFAIRS-AUDIT-01/`

Read the packet at the auditor commit named in the transmittal.
Do not work from an older packet copy.

## 2. Prompt for the planner

```text
Repository: sindhusinha10-cmyk/mp.
Your branch: arena/edcf8c4f-mp.
Auditor branch: arena/861081c9-mp.
Implementor branch: arena/fee670f7-mp.
Planner head audited: f9f6cd828ed09d9666141e3a45faffa302773380.
Implementor head audited: b6328a9ac59c9fbe4a8e01969f550e4a81446180.
Read auditor packet polity/audit/HANDWRITTEN-RESOURCE-CURRENT-AFFAIRS-AUDIT-01/.
Answer only the planner decisions in Files 00, 01, 02, 04, 06 and 09.

Decide these points:
1. Confirm that Chapter 28 facsimiles use two diagrams at 15 marks.
2. State whether Chapter 01 BY HAND drills keep one sketch as a separate drill rule.
3. Correct polity/resource/SHELF.md on the false Pandey identity.
4. Approve polity/resource/MANIFEST.csv fields from File 02 section 9.
5. Approve LINK, STATUS, COMMENCED, AS_OF and REVIEW_BY research fields.
6. Freeze Window A as 2020 to 2023 and Window B as 2024 to the as of date.
7. Decide the interim public label for polity/04-mains-answer.html.
8. Decide whether full Basu 513 OCR waits for a newer Basu acquisition.
9. Name the exact planner files to transfer to fee for R4.
10. Confirm Wave 0 before Wave 1A current placement and Wave 1B R4 run as parallel gated streams.

Save your ruling on arena/edcf8c4f-mp.
Use a new planner file named RULINGS-HANDWRITTEN-RESOURCE-CURRENT-01.md.
Place it beside the relevant planner blueprint or research file.
Return one commit hash and one file list.
Do not edit fee production files.
Do not copy auditor packet files into planner production folders.
```

## 3. Prompt for the implementor

```text
Repository: sindhusinha10-cmyk/mp.
Your branch only: arena/fee670f7-mp.
Auditor branch: arena/861081c9-mp.
Planner branch: arena/edcf8c4f-mp.
Your audited head: b6328a9ac59c9fbe4a8e01969f550e4a81446180.
Read auditor packet polity/audit/HANDWRITTEN-RESOURCE-CURRENT-AFFAIRS-AUDIT-01/.
Read planner files at the fixed planner commit sent with this prompt.
Start only after the transmittal names the planner ruling commit and auditor R3 acceptance.
Do not use a planner asset until the transfer file list names it.
This prompt covers Wave 0 corrections, placement checkers and Wave 1B R4.
Wave 1A content placement follows in separate chapter returns.

Work in this order:
1. Return R3 acceptance evidence for b6328a9 if the auditor has not closed it.
2. Correct Display Chapter 17, source 18-emergency.html, station s17-12.
3. Place Manipur President's Rule at s17-6 and s17-7 from Gazette sources.
4. Build check_current_affairs.py and check_links.py only after planner fields land.
5. Transfer Kalam files and OFL.txt from the named planner commit.
6. Wire the two font face rules with the {{A}} prefix.
7. Build tools/check_fonts.py with one broken fixture proof.
8. Add Kalam label mode to tools/handdraw.py.
9. Rewrite polity/work/28/MAINS-MODEL-FROM-CH01C.html into an R4 proof.
10. Make the English body fit the 15 mark band.
11. Draw two body diagrams in that 15 mark answer.
12. Build one Hindi proof and read every conjunct on screen.
13. Build tools/check_facsimile.py with broken fixtures.
14. Stop before R5 and return the R4 commit for auditor validation.

Never call a BY HAND drill a handwritten model.
Never call a practice question a previous year question.
Never paste a current item into a digest without its subject home.
Never add a fact to a station over 650 words before a split decision.
Return branch, commit, files, commands, exit codes and screenshots.
```

## 4. Prompt for the researcher

```text
Repository: sindhusinha10-cmyk/mp.
Auditor branch: arena/861081c9-mp.
Planner branch: arena/edcf8c4f-mp.
Implementor branch: arena/fee670f7-mp.
Read auditor Files 02, 04, 05 and 06 in this packet.
Use Window A for 2020 to 2023.
Use Window B for 2024 to 31 October 2026.

For every ledger row, return these fields:
EVENT_ID, EVENT, EVENT_DATE, STATUS, COMMENCED, AS_OF, REVIEW_BY.
PRIMARY_HOME, SECONDARY_HOMES, OLDER_CONTEXT, RULING_CHAIN.
CROSS_SUBJECT_TAGS, MP_ANGLE, SOURCE_OPENED, SOURCE_LOCATOR.
CONFIDENCE, GAP_IF_ANY.

Use Gazette, India Code, Supreme Court, Parliament and commission sources.
Use PMF, Vision and Mains 365 only as finders.
Open the primary source before writing the claim.
State assent and commencement separately.
State bench strength and later status for judgments.
State when no Madhya Pradesh angle exists.
Do not invent a Madhya Pradesh link.
Return one research file per chapter cluster.
Name the planner or researcher branch path in your return.
Do not edit served HTML.
```

## 5. Prompt for Architecture AI expansion

```text
Repository: sindhusinha10-cmyk/mp.
Auditor branch: arena/861081c9-mp.
Planner branch: arena/edcf8c4f-mp.
Implementor branch: arena/fee670f7-mp.
Expand only the approved wave named in the transmittal.
Read auditor Files 08, 09 and 13 before expanding.
Use one chapter per prompt part.
State source file names, not only display chapter names.
State station ids, word bands and split decisions.
State current ledger ids from File 05.
State older context and cross subject tags from File 06.
State figure ids, alt text duty and rendered type floor.
State the fact inventory and representation map required by File 13.
State WHAT, WHO, output, number and why it matters for every plate.
State handwritten duties only where the wave authorises them.
State commands and exit codes required in the return.
State stop conditions where a source is missing.
Do not expand a later wave into the same prompt.
Do not call a practice question a previous year question.
Do not place a current item only in a digest.
Return a multipart prompt if one chapter needs more than 1000 lines.
```

## 6. Prompt for the auditor on the next return

```text
Repository: sindhusinha10-cmyk/mp.
Auditor branch: arena/861081c9-mp.
Planner branch: arena/edcf8c4f-mp.
Implementor branch: arena/fee670f7-mp.
Audit the return commit named in the transmittal.
Read this packet before opening the return.
Check R3 closure before judging later waves.
Check Wave 0 findings RS-01 and CA-03 first.
Check current checker fixtures before reading prose.
Check font URLs from each built page directory.
Count facsimile words from visible body text.
Count body diagrams by marks.
Read Hindi conjuncts in the rendered proof.
Run station words and check_render.py.
Refuse any completion claim that mixes drills with models.
Return findings by HW, RS, CA, LC and WB id.
State chapter name, chapter number and branch in every finding.
```

## 7. Prompt for the visual first pilot

```text
Repository: sindhusinha10-cmyk/mp.
Your branch only: arena/fee670f7-mp.
Auditor branch: arena/861081c9-mp.
Planner branch: arena/edcf8c4f-mp.
Read File 13 in polity/audit/HANDWRITTEN-RESOURCE-CURRENT-AFFAIRS-AUDIT-01/.
Start only after the H1 instruments return passes auditor validation.
Build Pilot A for Display Chapter 24, Regulatory and Quasi Judicial Bodies.
Source file: 25-regulatory-quasi-judicial.html.
Inventory every fact before cutting prose.
Return polity/work/25/VISUAL-PILOT-REPRESENTATION-MAP.csv.
Split the five stations to at least seven teaching stations.
Build the regulator anatomy, tribunal route and digital regulation plates.
Open one official source for every current fact.
End with no station over 650 words.
End with no touched figure below 11 rendered px at 980 px width.
Return commands, exit codes, phone screenshots and print screenshots.
Stop before Pilot B for auditor validation.
```
