# Economy Steps 2 to 5: measured run record

Date: 2026-12-08
Branch: arena/deepai-master-factory
Subject: economy (136 Step 1 TOC books, 2,978 consolidated nodes)

## What was actually run

| Step | Action | Result |
|------|--------|--------|
| 2 | Deterministic re-link of all 136 books against runtime/step1/economy/skeleton.json, then subject merge | 136 of 136 books rebuilt, 6,810 claims, 5,649 placed on a TOC node (83.0%) |
| 3 | 513 covered chapters plus 1 gap register chapter, exam companions, checker sample | 514 chapters and 514 companions written; 6 of 12 checkers fail on a 16 chapter sample |
| 4 | Assembly and print proof | book.html 10.7 MB, book_proof.pdf 30.4 MB, 2,616 page objects |
| 5 | Subject release gate | verdict REJECTED, reasons and defect list persisted |

## Report status after the run

| Step | Validation | Testing |
|------|------------|---------|
| step2 | FAILED (5 of 6) | PASSED (1 of 1) |
| step3 | FAILED (4 of 8) | FAILED (0 of 1) |
| step4 | PASSED (9 of 9) | PASSED (3 of 3) |
| step5 | FAILED (4 of 6) | PASSED (4 of 4) |

## Why Step 2 fails

The re-link is correct and every unplaced block carries a recorded reason, but 1,161 of 6,810 claims sit on pages outside every TOC node sheet range, and four books have no placed claim at all. The current check bar in HEAD is 90 percent, so 83.0 percent fails it.

This is a Step 1 coverage limit, not a linker defect: the economy skeleton covers 2,951 of 2,978 nodes and records 96 gaps, and front and back matter pages fall outside the node ranges. Raising the ratio needs wider node sheet ranges or an explicit, reviewed rule for front matter. It cannot be reached by guessing a node for an uncovered page.

## Why Step 3 fails

The chapters reproduce linked source text with page and sheet locators, and they contain zero banned phase templates and zero U+2013 or U+2014 characters. They are not yet teaching prose:

- no curiosity opening, causal explanation or evidence discussion, so storytelling_teaching_style and data_fact_checker fail
- no Madhya Pradesh context in the sampled chapters, so mp_coverage fails
- no dated current affairs, so current_facts fails
- zero SVG elements and zero sr-only twins across all 514 chapters, so no chapter has a diagram with an accessible equivalent
- source scaffolding such as `## PDF sheet` and `### OCR additions` is still visible in the body text

The full checker pass over 514 chapters was attempted twice and did not complete; one run stalled for more than 25 minutes. The recorded evidence is a documented 16 chapter sample in runtime/step3/subjects/economy/checker_sample.json plus a full scan of all 514 files. The full pass is still outstanding and is named as a limitation, not reported as done.

## Why Step 5 rejects

The gate reports REJECTED because Step 3 is failing and no signed Owner record binds this exact book revision. It also carries the five independent critique findings. The gate never signs on the Owner's behalf.

## Artifacts

- runtime/reports/subjects/economy/step2 to step5: validation.json and testing.json
- runtime/reports/subjects/economy/step5/final_verdict.json: verdict, defects, suggestions
- runtime/step2/subject/economy/our_data.json: merged register with evidence hash
- runtime/step3/subjects/economy: 514 chapters, companions, critique.json, checker_sample.json
- runtime/step4/subjects/economy: book.html, book_proof.pdf
- runtime/step5/subjects/economy/verdict.json: subject gate record
- work/subjects/economy/step2-rebuild.json: per book rebuild ledger with prior and new evidence hashes

## Next actions

1. Widen Step 1 node sheet ranges or add a reviewed front matter rule, then re-run the Step 2 re-link and check the ratio against the 90 percent bar.
2. Add the teaching layer (curiosity opening, causal explanation, dated current facts, MP context) before claiming Step 3.
3. Add diagrams with sr-only twins where a figure genuinely explains the topic, and strip source scaffolding from rendered prose.
4. Complete the full 514 chapter checker pass.
5. Only then ask the Owner to sign the exact book revision.
