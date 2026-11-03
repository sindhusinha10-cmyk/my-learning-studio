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
