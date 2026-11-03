# Polity Volume 1 readiness status under the latest Architect ruling

**Measured:** 3 November 2026.
**Implementor tree:** `arena/fee670f7-mp` at `b489ce671ff042dc01de71a06f3b9f0ce18df570`.
**Ruling:** `polity/audit/ARCHITECT-DECISIONS-01.md`, latest D-5 supersession.

## Verdict

**READY FOR AUDIT.** The required gate suite passes. The print probe also passes. The separate visual census still finds 121 stations that need figures, so readiness is not publication certification and no figure is accepted by this status.

**PUBLICATION CERTIFIED is not issued.** The current queue has 31 blocked licence stories. A chapter may receive that label only after a chapter-level check confirms zero open blocker stories. No chapter-level certification is asserted here.

## Required checks

```text
cd /tmp/polity-b489 && bash tools/run_all_gates.sh --no-write
EXIT 0
12 of 12 gate scripts passed.

cd /tmp/polity-b489 && python3 tools/print_probe.py --book polity/book
EXIT 0
print_probe: every page carries its text to paper, but for what a page declares withheld
```

## Open work, not represented as complete

1. **Visuals:** the latest built-surface census reports 121 SV01 stations without a figure, table or image. The design register now contains 121 static SVG blueprints and 121 station-specific image prompts, plus three coverage anchors. They are specifications, not rendered or accepted artwork. Rendered measure and slug sign-off are still required.
2. **D-6 pairing:** 22 of the 121 visual stations have an open arithmetic duty in the fresh implementor register. The blueprint register pairs those visual jobs with their rule, derivation, worked example and exam use. Generated chapter orders place each W2 visual beside same-station W8 content and put open mechanics pairs first.
3. **Queue:** rebuilding from the current tree wrote 822 stories: 789 open, 2 accepted, 31 blocked. The 31 blockers concern missing asset licences. W7 interaction rows remain excluded under the Book Only ruling.
4. **Known correctness finding:** `check_units.py` exits 0 but reports 1 count without a base on 42 pages. Its W1 story remains open. This does not change the latest D-5 READY condition, which is based on the required gate suite.
5. **PYQ and provenance:** no official paper or signed 76-row provenance sheet is claimed complete. The D-2 and D-1 requirements remain with their assigned owners.

## Recorded commands and exits

```text
cd /tmp/polity-b489 && python3 tools/check_units.py
EXIT 0
UNIT CHECK: 1 count(s) without a base on 42 page(s).

cd /home/user/mp && python3 tools/census_built_surface.py --root /tmp/polity-b489/polity/book --check SV01 --json
EXIT 1
121 station sections have no figure, table or image. This is the visual inventory, not a gate-suite failure.

cd /home/user/mp && python3 tools/build_polity_stories.py --root /tmp/polity-b489 --index polity/blueprints/chapters/00-INDEX.md --out polity/speckit/STORY-LEDGER-01.tsv
EXIT 0
story builder wrote 822 rows; 40 historical W7 interaction rows excluded.

cd /home/user/mp && python3 tools/next_work.py --ledger polity/speckit/STORY-LEDGER-01.tsv --status
EXIT 0
789 open, 2 accepted, 31 blocked.

cd /home/user/mp && python3 tools/build_static_visual_blueprints.py --root /tmp/polity-b489 --source-label 'arena/fee670f7-mp at b489ce671ff042dc01de71a06f3b9f0ce18df570' --out polity/blueprints/STATIC-VISUAL-BLUEPRINTS-121-01.md
EXIT 0
121 station briefs, 22 open-mechanics priorities, 3 required coverage anchors.

cd /home/user/mp && python3 tools/tests/test_story_framework.py
EXIT 0
15 cases, 0 failures.

cd /home/user/mp && python3 tools/order_for.py --milestone 03 --ledger polity/speckit/STORY-LEDGER-01.tsv --root /tmp/polity-b489
EXIT 0
59 ready rows, 3 blocked rows held out; 9 W2/W8 same-station pairs, including 1 open-math pair first.
```

## Decision boundary

`READY FOR AUDIT` means the required gate scripts pass. It does not mean the 121 visual findings, open story rows, licence blocks or editorial sign-offs have disappeared. `PUBLICATION CERTIFIED` remains unavailable for the volume while blocker stories remain open. No production HTML was edited for this round.

## Four-batch publication review under the Chief Architect ultimatum

**Review disposition:** no batch is marked `ACCEPTED FOR PUBLICATION`. The 12-script gate suite passes, so the volume remains `READY FOR AUDIT`. The publication sign-off is withheld because the current measured tree does not contain the claimed D-1 or D-2 evidence, and every batch has missing W2 station visuals. This is a batch-level decision, not a row-by-row audit. No ledger row was force-closed and no new ledger was made.

**Measured tree:** implementor branch `arena/fee670f7-mp` at `b489ce671ff042dc01de71a06f3b9f0ce18df570`, read without switching to or pushing that branch.

### Evidence that contradicts the claimed closures

1. **D-1 is not evidenced as complete.** The planner workspace contains 76 provenance rows, 0 with complete provenance fields and 0 with signature fields. The measured implementor tree has no `polity/reference/` directory. The current ledger still reports 31 licence-blocked stories. The statement that the annexure is signed cannot be used to clear those blockers without the signed artifact.
2. **D-2 is not evidenced as complete.** The planner workspace has only `polity/reference/pyq/README.md`, with no paper files. The measured implementor tree has no `polity/reference/pyq/` directory. The README says the folder is empty of papers and specifies static files plus official source and digest fields. No paper was fabricated or taken from a live call.
3. **D-3 sign-off is absent.** The audit folder has three plate-render probe files, but no per-slug human sign-off record for the 818 figures counted by the mechanical gate. Mechanical syntax passing is not an editorial acceptance.
4. **SV01 remains open.** The separate census exits 1 with 121 station sections that have no figure, table or image. These are not among the twelve gate scripts that just passed. The 121 design specifications in `STATIC-VISUAL-BLUEPRINTS-121-01.md` are not rendered plates.
5. **Scope labels in the ultimatum do not match the current display index.** Numeric ranges are used as the batch authority. Display 03 is the Assembly and Display 07 is Fundamental Rights, both in Batch 1. Display 08 is DPSP and Fundamental Duties, Display 09 is Amendment, Displays 15 and 16 are the courts, Display 20 is Local Government, and Displays 27 and 28 are the prelims and mains question books. The supplied topic summaries place several of these subjects in other batches.

### Batch dispositions and exact repair deltas

1. **Batch 1, Displays 01 to 07: NOT ACCEPTED FOR PUBLICATION.** The current visual census has 39 missing station visuals in this range. Twelve licence-blocked stories map here, including two legacy asset rows assigned to Display 01 by their chapter prefix. **Required delta:** render the 39 station-specific static SVGs identified under Displays 01 to 07 in `STATIC-VISUAL-BLUEPRINTS-121-01.md`, add each plate to its matching station, and provide the publisher-completed provenance fields and signatures for the 12 blocked assets. Do not change chapter prose without a logged event.
2. **Batch 2, Displays 08 to 14: NOT ACCEPTED FOR PUBLICATION.** The current visual census has 22 missing station visuals. Seven licence-blocked stories map here. **Required delta:** render and place the 22 matching SVGs from the blueprint register, and provide completed provenance and publisher signatures for the seven blocked assets.
3. **Batch 3, Displays 15 to 21: NOT ACCEPTED FOR PUBLICATION.** The current visual census has 25 missing station visuals. Seven licence-blocked stories map here. **Required delta:** render and place the 25 matching SVGs, and provide completed provenance and publisher signatures for the seven blocked assets.
4. **Batch 4, Displays 22 to 28: NOT ACCEPTED FOR PUBLICATION.** The current visual census has 35 missing station visuals. Five licence-blocked stories map here. The required static UPSC and MPPSC papers are also absent. **Required delta:** render and place the 35 matching SVGs, provide provenance and publisher signatures for the five blocked assets, and add the official paper files named by the existing `polity/reference/pyq/README.md` with its required metadata, key status and digest. Do not create questions from memory or use live calls.

The four batches account for all 121 SV01 findings and all 31 licence-blocked stories. Batch 4 has the additional D-2 gap. The precise station IDs and source excerpts for every visual are already enumerated in the existing blueprint register. No truthful provenance value, signature, official paper or per-slug art approval can be supplied by an auditor without the underlying evidence. Until those exact artifact deltas are present and reviewed, the batches remain not accepted for publication.
