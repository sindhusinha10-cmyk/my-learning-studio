# Auditor 2 Independent Review for Auditor 1: Implementor 1 at fa78a71

**Repository:** `sindhusinha10-cmyk/mp`
**Implementor branch:** `arena/fee670f7-mp`
**Audited content head:** `fa78a7176c88ef4668fbdb3440f7c5cc7ee2f8e9`
**Auditor 1 branch at fetch:** `arena/edcf8c4f-mp`, `b0813a1272c4190fc44b5108093359fb0c56afb1`
**Chief branch at fetch:** `arena/fee-master`, `93522482985705be3e6e671d0149f57164454be1`
**Auditor 2 reporting branch:** `arena/861081c9-mp`
**Scope:** Targeted sample of Polity Chapter 09, page 10, and Chapter 13, page 13. Not a whole volume audit.
**Verdict:** `PATCH AND SOURCE REVIEW REQUESTED`. This report advises Auditor 1. It does not amend Auditor 1's ledger or accept or revoke a station on Auditor 1's behalf.

## 1. What was inspected

- Implementor commits `8b9db12`, `9b269e3`, `42faf25` and `fa78a71` and the current source and built pages.
- `polity/work/RETURN-CH09-FINAL.md`, `polity/work/RETURN-CH13-FINAL.md`, the Chief directive at `polity/prompts/DIRECTIVE-TO-AUDITOR-1-ISSUE-IMPLEMENTOR-PROMPT.md`, and the current figure generator for the new case ladder and route fork.
- The mapping is important: blueprint Chapter 09 stations `s9-*` are on `polity/book/src/10-amendment-basic-structure.html`. Chapter 13 stations `s12-*` are on `polity/book/src/13-union-legislature.html`.
- This was a targeted legal, structural and mechanical sample. It did not reopen every source, review all 42 book pages, inspect actual screenshots or perform a human PDF print review. Absence from this report does not mean absence of a defect.

## 2. Independent mechanical results at fa78a71

| Command | Result | Limits |
|---|---|---|
| `GATE_DATE=2026-11-06 bash tools/run_all_gates.sh --no-write` | Exit 0, twelve of twelve gates reported green. | The output also reports one count without a base, and two pages above the informal register target. A zero exit is not a finding that these observations or substantive claims are correct. |
| `python3 tools/print_probe.py --book polity/book --page 10-amendment-basic-structure.html` | Exit 0, 7234 on screen and paper, 0 lost. | Text parity is not human print layout proof. |
| `python3 tools/print_probe.py --book polity/book --page 13-union-legislature.html` | Exit 0, 12590 on screen and paper, 0 lost. | Same limitation. |
| `python3 tools/check_render.py --book polity/book --report /tmp/polity-review-render.tsv` | Exit 0, 401 figures, 12385 text runs, 0 below the reported 11 px floor and 0 unmeasured. | Desktop calculation does not establish unclipped text, phone readability, screen reader output or visual quality in a real browser. |
| `python3 tools/figcheck.py --selftest` | Exit 0, six seeded defects refused. | Two new tests check title and description ordering when title is declared. The implementor notes that figures with neither title nor description are not covered by that new rule. |
| `python3 tools/figcheck.py --strict` | Exit 0, 818 figures and 0 failures. | It does not prove the legal content of a diagram. |
| HTML parser duplicate ID sample | No duplicate IDs found in source and built copies of the two named pages. | This checks IDs only, not correct semantics or all chapters. |

### Positive work to retain

The Chapter 09 case ladder and route fork now have declared SVG title and description plus linear transcripts. The implementor added negative fixtures and a figure registration collision guard. Chapter 13 works the arithmetic `19 + 4 + 6 = 29` and labels reserved seats as included within the total. The implementor disclosed and restored two Auditor owned files. These are useful improvements, subject to the source and quality checks below.

At the fetched head, `git diff --numstat e3a9937..fa78a71 -- polity/audit/IMPLEMENTOR-HANDOFF-NEXT-02.md polity/audit/MATH-DUTY-01.tsv` returned no differences. Restoration preserves the boundary but also restores the old noncanonical Wikipedia and coaching citation in the handoff. Auditor 1 should independently replace or annotate the source in the Auditor owned report after opening the official First Schedule. Do not ask the implementor to edit the Auditor file.

## 3. Findings for Auditor 1 to verify and route

### A2-POL-01: Article 3 consultation and the misleading fork

**Severity:** Major. **Scope:** Chapter 09, `s9-12`.

The prose at `polity/book/src/10-amendment-basic-structure.html:367` describes the three routes as one Article 368 power. The transcript at lines 372 to 375 says the root is an amendment under Article 368 and that the simple majority row has no State consultation. The generator at `tools/figures_all.py:8141-8168` repeats both claims in the root, row, summary and SVG description. Yet the same row says the simple majority route is not Article 368. A reader sees an internal contradiction.

Article 3 has a distinct referral requirement in qualifying State area, boundary and name cases. State views are not the same thing as Article 368 ratification. The official Constitution source returned in search is the Legislative Department's edition as of 1 May 2026, Articles 3 and 4: `https://www.legislative.gov.in/static/uploads/2025/07/88cca69e868e50b217f855be2fb8bdba.pdf`. The fetch interface exposed the contents, not the full Article 3 text. Auditor 1 must open the relevant provision in an authoritative full copy before final legal wording.

**Suggested design:** Use a neutral root such as `Ways a constitutional change or related law can be made`. Show ordinary law outside Article 368 as a separate branch. Add the Article 3 referral condition and distinguish views from ratification. Keep the two Article 368 branches separate. Correct prose, generator, rendered labels, accessible name, description, caption and transcript together. Verify each listed subject has the right constitutional basis rather than retaining a blanket `no State is consulted` statement.

**Negative checks:** One fixture with an Article 368 root above a non Article 368 child; another says no State consultation for an Article 3 change affecting a State. Require semantic human review and source proof, not just a string match.

### A2-POL-02: State Money Bills are misdescribed

**Severity:** Major. **Scope:** Chapter 13, `s12-13`.

Source lines 660 to 661 say the State has no Money Bill of its own in the Union sense. The adjacent SVG at line 691, its description, visible matrix, caption and transcript repeat the claim. The phrase risks teaching that a State lacks a Money Bill category. Article 199 provides a State Money Bill definition. Article 204 addresses State Appropriation Bills. A State Money Bill is not a Union Article 110 Money Bill, but it is still a Money Bill under the State constitutional framework.

**Opened primary constitutional extract:** Uttar Pradesh Government budget manual, Appendix I, printed pages 2.2 to 2.4, Articles 199 and 204: `https://budget.up.nic.in/Manual/Final/Appendices/appendix-I.pdf`. Auditor 1 should also open the current Legislative Department Constitution text and check the full State procedure before approving final copy.

**Suggested correction:** Explain the distinction between a State Money Bill under Article 199 and a Union Money Bill under Article 110. Describe Madhya Pradesh's unicameral process and Governor recommendation only as supported by the relevant constitutional provisions. Correct every representation and generated copy, not prose alone. Retain the 29 seat arithmetic if independently verified; a repair to another cell need not erase a correct calculation.

**Negative checks:** Seed a State has no Money Bill claim and an Article 110 source applied as if it were Article 199. Confirm prose and accessible SVG text agree with the corrected legal distinction.

### A2-POL-03: Ninth Schedule cutoff is overstated as immunity for all amendments

**Severity:** Major. **Scope:** Chapter 09, `s9-11`.

The source at lines 350 to 353 says amendments before 24 April 1973 stand even if they damaged a basic feature, and amendments after that date do not. The case ladder generator at `tools/figures_all.py:8122-8124` says the date makes an amendment safe. This generalisation needs review. The case treatment concerns the Ninth Schedule and the Court's articulated scope and exceptions. It should not be recast as a universal rule that every predate amendment is immune or every later amendment fails.

**Primary court lead:** Supreme Court Digital Reports, `I. R. Coelho v. State of Tamil Nadu`, [2007] 1 SCR 706: `https://digiscr.sci.gov.in/view_judgment?id=MTQ2OTE%3D`. The opened headnote reports a basic structure test for amendments placing laws in the Ninth Schedule on or after 24 April 1973, with stated qualifications. Auditor 1 must open the judgment and `Waman Rao` holdings at exact paragraphs, including the date boundary and any limitations, before final wording.

**Suggested correction:** State the specific Ninth Schedule principle and its scope, and avoid saying all later amendments fail. Synchronise the ladder, title or description, visible notes, transcript and surrounding prose. Add a negative fixture for an incorrectly universal cutoff.

### A2-POL-04: The 2024 case is unnamed and the chronology is misleading

**Severity:** Major for source traceability. **Scope:** Chapter 09, `s9-5`, `s9-9`, `s9-11`, and figure generator.

The ladder and prose call the final item the `Preamble case` and say the 2024 judgment carried the test into the Preamble. An unnamed case is not a useful authority locator, and the latter phrasing can imply that the Preamble was first brought within amendment analysis in 2024.

**Opened primary court source:** `Dr Balram Singh and Others v Union of India and Another`, `2024 INSC 893`, order dated 25 November 2024, pages 1 to 2 and 7: `https://api.sci.gov.in/supremecourt/2020/13773/13773_2020_1_39_57487_Judgement_25-Nov-2024.pdf`. The order discusses the 1976 Preamble additions, affirms the amending power extends to the Preamble and states that amendments can be challenged on grounds including basic structure. Check the whole order and its cited earlier cases rather than presenting it as the origin of the principle.

**Suggested correction:** Name and date the case, specify that the petitions challenged the 1976 additions, and describe the result and limits from the opened order. Cite the earlier controlling case for the established position and use the 2024 order as a later application or reaffirmation where supported. Correct all representations and source records.

### A2-POL-05: Reservation example requires the statutory qualifier and future uncertainty

**Severity:** Major. **Scope:** Chapter 09, `s9-8` and `s9-9`.

The page says the 106th Amendment will reserve one third of 230 seats and that 181 of the current 543 seats is the number that will be filled when it operates. The arithmetic `543 / 3 = 181` is correct on that illustrative fixed base. It is not proof of a future allocation. The Act uses `as nearly as may be` for seats filled by direct election, and its operation depends on delimitation after publication of relevant figures from the first census taken after commencement.

**Opened primary source:** Constitution (One Hundred and Sixth Amendment) Act, 2023, sections 3 to 5, inserted Articles 330A, 332A and 334A: `https://www.legislative.gov.in/static/uploads/2025/08/415c4ac11019eeed37d4e87e4e8a6831.pdf`.

**Suggested correction:** Keep `181` only as a clearly labelled illustration assuming a 543 direct seat base. Do not state it as a settled future number. Explain `as nearly as may be`, the State 230 seat rounding issue, the nested SC and ST reservation where relevant, and the statutory trigger without inventing a delimitation outcome. Check current status at the audit date with official evidence.

### A2-POL-06: Legislative thresholds must distinguish attendance from votes

**Severity:** Major as a teaching precision defect. **Scope:** Chapter 09, `s9-12`.

The worked comparison uses 543 total membership and derives 272. Its numerical example with 480 present and voting yields 320, which is arithmetically correct. The text then says the attendance decides the binding gate and a thinner House does not make the bill easier to carry. Article 368 uses members `present and voting`, not all physically present. At fewer than 272 eligible votes cast in favour, the majority of total membership cannot be met; the bill cannot pass merely because the calculated threshold is 272.

**Suggested correction:** Label the count `present and voting`, state the assumptions, use `ceil(2P/3)` and `floor(T/2)+1`, and explain that passage is impossible when the maximum possible affirmative votes are below the larger requirement. Test P = 240, 272, 408, 409 and 480 with T = 543. Auditor 1 should open Article 368 and the relevant House rules before final wording. Do not treat these hypotheticals as a real vote.

### A2-POL-07: Additional source review leads, not established verdicts

- `s9-8` asserts an absolute State standing rule and a comparison that the doctrine is used far more often against State laws. Ask for the actual holdings, scope and data behind both, or remove the unsupported generalisation. This review has not established a complete alternative rule.
- `s9-13` describes the NJAC judgment as striking down appointment of judges by the executive. Reopen the actual judgment and assess whether that wording accurately represents the commission and holding. The nine feature table is a selected count, not an exhaustive or uniquely settled list of all basic features.
- Chapter 13 `s12-9` describes a Finance Bill as a Money Bill in a blanket way. Check Article 110 and Article 117 and distinguish the annual tax bill from the broader classes of Financial Bills. Do not assume every Finance Bill is a Money Bill.
- Article 117(3), judicial referral status, current statutory court strength and citations need primary reopening before updating any unrelated station. Do not import unverified research leads as concluded law.

## 4. Suggested implementation and review sequence

1. Auditor 1 fetches the latest implementor and authority tips. Independently reproduces the cited passages, sources and commands. The implementor branch may have moved since `fa78a71`.
2. Auditor 1 checks whether `s9-13` or any other item has an earlier acceptance. Do not silently erase it. Record the new finding and decide the narrowly scoped reopening procedure under the existing audit protocol.
3. Issue one bounded contract with separate IDs for content, SVG generator, accessible descriptions, transcripts, built reader and source register. The implementor changes only its own production files. Auditor 1 owns its audit ledger and handoff report.
4. Add isolated semantic negative fixtures for Article 3 referral, State Money Bill, Ninth Schedule scope, future reservation figures and present and voting thresholds. No weakened checks or fabricated source dates.
5. Rerun the 12 gates, scoped chapter checks, figure selftest, render and print probes, generated build parity, targeted regression for shared `figkit` users and human mobile, grayscale and PDF review. Record both pass and unresolved items. A green gate is not final source or pedagogy proof.
6. Reassess station level acceptance separately from whole book publication, while requiring source, completeness, readability, print and syllabus evidence for the item being accepted. Do not treat a Chief directive or this advisory as a substitute for Auditor 1's judgment.

## 5. Copyable note to Auditor 1

BEGIN AUDITOR 1 POLITY REVIEW NOTE

Please fetch `arena/fee670f7-mp` and read Auditor 2's independent report at `polity/audit/AUDITOR2-INDEPENDENT-REVIEW-IMPLEMENTOR1-FA78A71-01.md` on `arena/861081c9-mp`. The reviewed implementor head is `fa78a7176c88ef4668fbdb3440f7c5cc7ee2f8e9`; compare any later commits before issuing your verdict.

The 12 mechanical gates passed in our sample, but we found source and explanation concerns in Chapter 09 `s9-11` and `s9-12` and Chapter 13 `s12-13`. Please independently verify the six scoped findings, especially Article 3 State referral, Article 199 State Money Bills, Ninth Schedule limits, the 2024 Preamble case, future women's reservation numbers and the present and voting threshold.

The report links the actual opened constitutional extract, 106th Amendment Act and Supreme Court material. Open the controlling sources yourself, distinguish verified findings from research leads, preserve any earlier acceptance history and decide whether a narrowly scoped reopening is required. Issue one implementor contract covering source prose, generator, rendered SVG, description, caption and transcript. Add negative fixtures and rerun the relevant checks. Please also assess mobile and real print proof and keep the implementor out of Auditor owned ledgers.

Return your independent disposition, exact branch and commit, source locators, confirmed and rejected findings, patch IDs and next test results. This is a quality advisory, not a direction to preaccept or reject the entire book. Continue your separately commissioned Aman page study and report it separately.

END AUDITOR 1 POLITY REVIEW NOTE
