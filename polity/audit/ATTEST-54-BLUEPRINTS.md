# Attestation 54: blueprints brought to parity, and the ledger after it

**What this closes** FR-12 of `polity/speckit/01-SPECIFICATION.md` and wave W3 of the story ledger, which had 16 open rows against a served book.
**Tree measured** `arena/fee670f7-mp` at **`0511aed`**, fresh unpack to `/tmp/v54`.

## 1. The result, from the command

```text
python3 tools/blueprint_parity.py --root /tmp/v54    exit 0
28 displays, 0 mismatches. Every display MATCH.
```

**Before:** 16 of 28 displays disagreed, the worst being display 26 at +9, display 07 at +4 and display 27 with no blueprint at all.

## 2. How, and what I refused to do to get there

Regeneration, not reconciliation by hand. `polity/blueprints/build_chapter_blueprints.py` was re-run against the served tree with `LIVE_ROOT=/tmp/v54`, so every station count, word count and figure count in all 28 blueprint heads is measured from the book the reader gets, stamped `fee670f7-mp@0511aed`.

**I did not touch the checker.** `tools/blueprint_parity.py` still counts what it counted before. The 16 disagreements closed because the blueprints moved to the book, not because the book's ruler was bent.

## 3. The three real defects found while doing it

1. **The generator counted page furniture as a station.** Its ruler was every `h2` with an id, and every page carries one such heading for its panel, `id="panel-12-union-executive"`. So every display read one station per page too high, and the regeneration first produced 26 mismatches of exactly that shape, all `SERVED SHORT`. The ruler is now `data-nav`, which is the definition every other tool in this repository uses and the definition written into `02-TECHNICAL-PLAN.md` section 5. **This is a defect in my own blueprint tool, found by trying to use it.**
2. **The plan checks for display 23 had been failing the whole build.** The authored design half named its topic homes with shorthand, `nhrc`, `cbi`, `mp`, `niti`, `cic`, `cvc`, `lokpal`, `nia`, `ndma`, and none of them is a station id, so `validate()` reported twelve problems and the generator exited 1. **Every earlier run of this script on this branch was red and nobody read the tail.** Re-pointed to the live ids: `s23-1` NITI, `s23-2` NHRC, `s23-5` the information chain, `s23-6` CVC, `s23-7` CBI, `s23-8` Lokpal, `s23-9` NIA, `s23-10` NDMA, `s23-14` the State bodies. The build is now clean and says so.
3. **`blueprint_parity.py` exited 1 on an unreadable tree**, which is the convention this project forbids: 2 means "I could not read the thing". Fixed, and the fixture proves it.

## 4. The check had no test, which by our own rule made it not a check

`tools/tests/test_blueprint_parity.py`, **5 cases, 0 failures**: two displays in parity, a blueprint behind its page (`BLUEPRINT STALE` with its delta printed), a blueprint ahead of its page (`SERVED SHORT`), a served display the index does not carry (`NO BLUEPRINT`), and a page whose only extra `h2` is the panel heading, which must count as one station and not two. The last fixture is the exact defect in section 3.1, so it cannot come back.

One fixture was wrong on its first run and I fixed the fixture, not the tool: a page numbered `12-` is display **11** in the map, so the index row had to say 11.

## 5. Housekeeping that the regeneration forced

`polity/blueprints/chapters/28-handwritten-rule.md` is a standing rule, not a measurement, and the regeneration left it orphaned with no index row. It is moved to `polity/blueprints/STANDING-28-HANDWRITTEN-RULE.md` with a header saying it is not generated. Nothing was deleted.

## 6. The ledger after it

```text
python3 tools/build_polity_stories.py --root /tmp/v54 --index polity/blueprints/chapters/00-INDEX.md --check
story builder: ledger is current, 862 rows        exit 0

python3 tools/next_work.py --status
862 stories, 829 open, 0 dev done, 2 accepted, 31 blocked
W1 3   W2 121   W4 32   W5 3 open and 31 blocked   W6 26   W7 40   W8 604
```

**W3 is gone: 16 rows to none, because the surface changed.** That is the mechanism doing what the amendment said it would, without a single row being ticked by hand.

## 7. Suites

```text
test_blueprint_parity.py          5 cases, 0 failures   exit 0
test_representation_audit.py     11 cases, 0 failures   exit 0
test_story_framework.py          12 cases, 0 failures   exit 0
test_census_built_surface.py     19 cases, 0 failures   exit 0
nodash.py                                               exit 0
```

## 8. What this does not claim

Blueprint parity is the maps agreeing with the ground. It is not the ground being right. **829 stories remain open, 31 are blocked on asset licences that do not exist in the tree, and no plate has a human signature.** The volume is not ready for a certificate and this document does not say it is.
