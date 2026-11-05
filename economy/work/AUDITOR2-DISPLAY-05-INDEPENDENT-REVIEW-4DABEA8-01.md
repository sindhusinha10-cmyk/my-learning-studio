# Auditor 2 Independent Review: Economy Display 05

**Branch:** `arena/861081c9-mp`.
**Audited content commit:** `4dabea849c779313219f702a50f10477ebe57363`.
**Scope:** First inspection of `economy/book/src/05-budget-tax-expenditure.html`, `economy/research/research-result/RR-21-ch05-d1-research.md` and Kilo's return. This is not a full source, image, syllabus or human print audit.
**Verdict:** `PATCH REQUIRED`. Display 05 is not accepted.

## Evidence actually opened

1. Ministry of Finance, *Key to the Budget Documents 2026 to 2027*, sections on the Annual Financial Statement and Demands for Grants, PDF https://www.indiabudget.gov.in/doc/Key_to_Budget_Document_2026.pdf. The official source separates charged and voted expenditure and says the required demands are submitted to the Lok Sabha. It also explains that grants in aid can fund assets of recipient bodies while being revenue expenditure in the Union's books.
2. GST Council Secretariat, 43rd Council meeting agenda, 2021, https://gstcouncil.gov.in/node/3908. The agenda records recommendations and government notifications. For the controlling legal text also reopen Constitution Article 279A and the applicable GST legislation before drafting the legal detail. Do not present a 2021 agenda as a current rate schedule.
3. Deposited `economy/resource/Indian Economy (Vivek Singh) (z-library.sk, 1lib.sk, z-lib.sk).pdf`, seventh edition 2023 to 2024, SHA-256 `cf918e7e600789cac608601927509c5975148341220a95cfcd72046fabc54d34`. Physical PDF pages 158, 160, 163 and 185, printed pages 146, 148, 151 and 173, open a budget chapter, procedure, classification and GST section. This is a dated conceptual lead, not an official current budget or authority for constitutional wording.

The online official sources were opened for this review. They have not been deposited or registered as verified official source packs by this return. Check edition, permissions, dates, exact pages and later changes before use.

## Findings and patch orders

### D05-01: Union budget process and constitutional division

Line 62 and the SVG around lines 81 to 98 say Demands for Grants are voted by Parliament. Article 113 specifies voting by the House of the People. Charged expenditure is not submitted to that vote. The illustration places the Finance Bill as a mandatory final step after the Appropriation Act, while the budget documents distinguish the tax proposal from expenditure authorisation. A Bill proposes provisions; enactment and commencement need their own treatment.

**Kilo:** Rebuild the source based process with the Lok Sabha vote, charged versus voted distinction, appropriation and tax route accurately labelled. Cite Articles 112 to 114 and the actual budget documents. Use a branching diagram if that is the correct evidence form. Provide original negative cases for charged expenditure and a proposed Bill treated as already enacted.

### D05-02: GST Council and tax claims

Line 156 says the GST Council decides rates; lines 295 to 298 also assign it revenue sharing. Article 279A uses the Council's recommendation function, and statutory notification, implementation and settlement routes require distinction. The statement that input tax credit removes cascading needs its actual scope and restrictions, not an unconditional promise. Gross receipts, IGST settlement, the different GST components and compensation cannot be collapsed into one identical sharing rule.

**Kilo:** Verify current constitutional and statutory sources, explain recommendation and implementation separately, and scope credit and revenue treatment. Treat destination effects and compensation history as evidence based claims with explicit period and caveats. Add negative tests for a recommendation mislabelled as a binding rate and a gross collection labelled as one State's own revenue.

### D05-03: Mislabelled synthetic scatter and buoyancy

In E05-S2, the horizontal axis points right. The point at x=400 is labelled high GDP growth while a point at x=800 is labelled low GDP growth. The SVG description promises indexed tax lines and an annual growth scatter, but the visible object shows unlabelled circles without data, scale, period, source or illustrative designation. A growth rate ratio is undefined when the GDP growth denominator is zero and needs period and sign interpretation.

**Kilo:** Choose a truthful representation based on the teaching task. If conceptual, clearly label it and ensure coordinates match direction; if data based, give the real series, provenance, units, vintage and data twin. Define buoyancy and its conditions with an original worked calculation and zero denominator negative case. Do not portray invented points as evidence.

### D05-04: Expenditure classification and human exam proof

Line 288 categorically says revenue expenditure does not create assets. The official budget guide distinguishes assets of the Government of India from assets funded by grants and created by grantee bodies. The current sentence erases that qualification. The model answer is typed and does not fulfil the separate genuine handwritten Mains proof requirement.

**Kilo:** Correct the classification, compare capital outlay, loans and grants with a source bound worked example, and keep model material labelled. Obtain the required actual handwritten answer, hand diagram, transcript and examiner detail rather than replacing human evidence with typed prose.

### D05-05: Structure, legibility and evidence status

An independent Python HTMLParser stack probe found nested paragraphs at lines 259 and 280, a closing paragraph mismatch at line 266, and mismatched question header closures at lines 287 and 289. The four SVGs declare 20 units in a 1200 unit viewBox. At 640 CSS pixels their rendered size is approximately 10.67 pixels, below the 11 pixel Economy floor. E05-S1 uses white text on a white stage fill, causing an evident contrast failure. Measure actual responsive and print output.

RR-21 treats every subtopic as a gap and asserts no economics textbook chapter is deposited. The opened chapter above disproves that blanket presence claim. A named gap is honest but is not completed D1 research. Source files must be opened at actual locators, and official releases remain distinct from textbooks.

**Kilo:** Repair semantic markup, add parser and accessibility negative fixtures, correct colour contrast and actual rendered font sizes, and independently render desktop, mobile, grayscale and A4 PDF. Replace the blanket source absence claim with actual page based evidence and remaining gaps. Preserve all data and do not bulk mark assets or research complete.

## Reproduced checks

| Command | Exit and result |
|---|---|
| `python3 economy/work/speckit_unit_check.py --unit SKU-CH05 --mode implementation` | 1; 12 findings, including missing built assets, representations, research and story completion. |
| `python3 economy/work/research_result_check.py economy/research/research-result/RR-21-ch05-d1-research.md` | 0; routing only, not substantive source validation. |
| `python3 -m unittest discover -s economy/work/tests` | 1; two failures among 37 tests. |
| `python3 economy/work/audit_economy.py` | 1; seven global gates and five draft files. |
| `python3 tools/check_english.py` | 1; 23 findings. |

Return the exact pushed patch and source locators, show each seeded failure and clean control, rerun the full affected acceptance sequence and strict audit, and provide human proof. Auditor 2 reopens and retests independently before acceptance.
