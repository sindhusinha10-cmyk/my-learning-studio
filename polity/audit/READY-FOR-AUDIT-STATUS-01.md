# Polity Volume 1: readiness status under Architect ruling D-5

**Date measured:** 3 November 2026.
**Measured tree:** `/tmp/v54`, export of `arena/fee670f7-mp` at `0511aed`.
**Ruling:** `polity/audit/ARCHITECT-DECISIONS-01.md`, binding response recorded at its end.

## Verdict

**NOT YET READY FOR AUDIT.** This is not a publication certification decision. Under D-5, READY FOR AUDIT requires all mechanical gates, lint scripts and print probes to pass with exit 0. The official twelve gate suite and the print probe pass, but the whole built-surface census returns exit 1 with nine failed checks. I will not label the volume ready while that required mechanical census is red.

## Commands and exits

```text
cd /tmp/v54 && bash tools/run_all_gates.sh
EXIT 0
VERDICT: GREEN. twelve of twelve exited 0 on 2026-11-03.

cd /tmp/v54 && python3 tools/print_probe.py --book polity/book
EXIT 0
print_probe: every page carries its text to paper, but for what a page declares withheld

cd /home/user/mp && python3 tools/census_built_surface.py --root /tmp/v54/polity/book
EXIT 1
census_built_surface: 9 check(s) failed: DV01 FC01 IX01 LS01 MD01 PW01 RF01 SC01 SV01

cd /tmp/v54 && python3 tools/check_units.py
EXIT 0
UNIT CHECK: 21 count(s) without a base on 42 page(s).

cd /tmp/v54 && python3 tools/check_copy.py
EXIT 0
42 file(s) scanned, 0 line(s) that talk about the page.

cd /tmp/v54 && python3 tools/check_links.py
EXIT 0
12 link blocks on 42 pages, 0 failure line(s).
```

The three extra lint commands exited zero, but `check_units.py` reports 21 findings. The census exit 1 is dispositive for the D-5 condition that *all* mechanical gates and lints pass. An exit code alone does not erase a finding printed by a tool whose report identifies unresolved defects.

## Remaining facts, not called complete

- Ledger: 862 stories, 829 open, 2 accepted, 31 blocked.
- Census findings: duplicate station ids, fact cards, reveal and print twins, lists, facsimile labels, PYQ labels, raster pages, scene plates and station visuals remain open.
- Asset provenance: `polity/reference/PROVENANCE-PAGE-01.tsv` is a 76 row publisher intake sheet. It is blank for source, licence, date, holder and signature. It does not itself license an asset or unblock any raster.
- Official papers: `polity/reference/pyq/README.md` records the intake contract. The directory contains no official paper, so authored questions remain MODEL.

## Conditions to change this verdict

1. Resolve the nine census checks without editing the gates in the commit that turns them green.
2. Rerun the full twelve gate suite, census, lint scripts and print probe against a fresh export of the implementor's pushed tree.
3. Publish the exact commands, exits and finding counts. Only then change the label to READY FOR AUDIT.

`PUBLICATION CERTIFIED` remains a separate, stricter label under D-5: every gate passed and zero open blocker stories in the ledger. The ledger is not empty.
