MILESTONE 23 | Non-Constitutional Bodies
PAGES    24-non-constitutional-bodies.html
SCOPE    chapter-level batch; the story rows below are station and defect evidence, not separate approvals
QUEUE    16 ready row(s), 1 blocked row(s) held outside the batch

ACCEPTANCE
Submit this chapter as one batch. Every listed unblocked row must meet its own acceptance criteria. Keep its station rows as the evidence checklist. Run the listed commands, then the full board and print regression.

EVIDENCE FROM THE GENERATED LEDGER
| Story | Wave | Kind | Station | Today | Carrier | Accept | Command | Negative |
|---|---|---|---|---|---|---|---|---|
| P-COR-002 | W1 | correctness | s23-17 | s23-17 printed twice on one page | one anchor, not two | no station id appears twice on a page | python3 tools/census_built_surface.py --check DV01 | a repeated station id must fail DV01 |
| P-SV-089 | W2 | station-visual | s23-17 | 343 words in the section today, no figure, no table, no image | figure or table inside the station section | the station section carries a figure or a table and the census returns no SV01 finding for it | python3 tools/census_built_surface.py --check SV01 | delete the figure from that one section and SV01 must fire on that station id |
| P-SV-090 | W2 | station-visual | s23-18 | 304 words in the section today, no figure, no table, no image | figure or table inside the station section | the station section carries a figure or a table and the census returns no SV01 finding for it | python3 tools/census_built_surface.py --check SV01 | delete the figure from that one section and SV01 must fire on that station id |
| P-RP05-24-non-constitutional--s23-1 | W8 | arithmetic | s23-1 | 1 RP05 finding(s) on this station: Bodies made by resolution | a worked sum with rule, derivation, example and error | the station returns no RP05 finding, and no other unit gained one | python3 tools/representation_audit.py --root /tmp/polity-0511 --check RP05 --page 24-non-constitutional-bodies.html --station s23-1 | deleting the worked line must fail again |
| P-RP05-24-non-constitutional--s23-13 | W8 | arithmetic | s23-13 | 1 RP05 finding(s) on this station: Delimitation | a worked sum with rule, derivation, example and error | the station returns no RP05 finding, and no other unit gained one | python3 tools/representation_audit.py --root /tmp/polity-0511 --check RP05 --page 24-non-constitutional-bodies.html --station s23-13 | deleting the worked line must fail again |
| P-RP05-24-non-constitutional--s23-14 | W8 | arithmetic | s23-14 | 1 RP05 finding(s) on this station: Madhya Pradesh's five bodies | a worked sum with rule, derivation, example and error | the station returns no RP05 finding, and no other unit gained one | python3 tools/representation_audit.py --root /tmp/polity-0511 --check RP05 --page 24-non-constitutional-bodies.html --station s23-14 | deleting the worked line must fail again |
| P-RP05-24-non-constitutional--s23-15 | W8 | arithmetic | s23-15 | 1 RP05 finding(s) on this station: Two windows | a worked sum with rule, derivation, example and error | the station returns no RP05 finding, and no other unit gained one | python3 tools/representation_audit.py --root /tmp/polity-0511 --check RP05 --page 24-non-constitutional-bodies.html --station s23-15 | deleting the worked line must fail again |
| P-RP05-24-non-constitutional--s23-17 | W8 | arithmetic | s23-17 | 1 RP05 finding(s) on this station: Current affairs | a worked sum with rule, derivation, example and error | the station returns no RP05 finding, and no other unit gained one | python3 tools/representation_audit.py --root /tmp/polity-0511 --check RP05 --page 24-non-constitutional-bodies.html --station s23-17 | deleting the worked line must fail again |
| P-RP05-24-non-constitutional--s23-2 | W8 | arithmetic | s23-2 | 1 RP05 finding(s) on this station: The National Human Rights Commission | a worked sum with rule, derivation, example and error | the station returns no RP05 finding, and no other unit gained one | python3 tools/representation_audit.py --root /tmp/polity-0511 --check RP05 --page 24-non-constitutional-bodies.html --station s23-2 | deleting the worked line must fail again |
| P-RP05-24-non-constitutional--s23-5 | W8 | arithmetic | s23-5 | 1 RP05 finding(s) on this station: The information chain | a worked sum with rule, derivation, example and error | the station returns no RP05 finding, and no other unit gained one | python3 tools/representation_audit.py --root /tmp/polity-0511 --check RP05 --page 24-non-constitutional-bodies.html --station s23-5 | deleting the worked line must fail again |
| P-RP05-24-non-constitutional--s23-8 | W8 | arithmetic | s23-8 | 1 RP05 finding(s) on this station: The Lokpal | a worked sum with rule, derivation, example and error | the station returns no RP05 finding, and no other unit gained one | python3 tools/representation_audit.py --root /tmp/polity-0511 --check RP05 --page 24-non-constitutional-bodies.html --station s23-8 | deleting the worked line must fail again |
| P-FC-028 | W4 | fact-card | page | no fact or myth block on the page | a fact card with claim, verdict, evidence, source and page | the chapter carries a fact card and FC01 returns no finding for it | python3 tools/census_built_surface.py --check FC01 | a card with no openable source page must be refused in review |
| P-RP02-24-non-constitutional- | W8 | structure | page | 1 RP02 finding(s) on this page | native lists where the prose already enumerates | the page returns no RP02 finding, and no other unit gained one | python3 tools/representation_audit.py --root /tmp/polity-0511 --check RP02 --page 24-non-constitutional-bodies.html | removing the list must make the command fail again |
| P-RP07-24-non-constitutional- | W8 | raster | page | 1 RP07 finding(s) on this page | one served raster with an overlay contract | the page returns no RP07 finding, and no other unit gained one | python3 tools/representation_audit.py --root /tmp/polity-0511 --check RP07 --page 24-non-constitutional-bodies.html | a page serving no raster must fail again |
| P-LS01-24-non-constitutional-bo | W6 | structure | page | 1 finding(s): page over 4000 words with no list | a real list where the paragraph already enumerates | the page returns no LS01 finding | python3 tools/census_built_surface.py --check LS01 | a page over the floor with no list must fail |
| P-RP08-24-non-constitutional- | W8 | interaction | page | 1 RP08 finding(s) on this page | one static first interactive pattern | the page returns no RP08 finding, and no other unit gained one | python3 tools/representation_audit.py --root /tmp/polity-0511 --check RP08 --page 24-non-constitutional-bodies.html | removing the reveal must fail again |

BLOCKED AND NOT ASSIGNED
- P-RF01-24-non-constitutional-bo: 24-non-constitutional-bodies.html; held because licence: no asset licence recorded in the tree

VOLUME-WIDE QUEUE ROWS NOT DROPPED OR INCLUDED IN THIS CHAPTER BATCH
- P-COR-001: a base word for every count; 21 counts without a base on 42 pages, gate exits 0 anyway
- P-COR-003: an exemption that waives only its own reason; probe returns ACCEPTED today, a banned raster passes

CHAPTER REGRESSION
`python3 tools/next_work.py --status`
`bash tools/run_all_gates.sh --no-write`
`python3 tools/print_probe.py --book polity/book`

BOOK ONLY
Static content only. A former W7 teaching need may return only as a static sidebar, an Exam Trap comparison table, or a 4:3 Mains diagram sketch. No interaction or runtime content.

DO NOT
1. no instrument, no register of the auditor's, and no gate is edited in any commit
2. no asset is served whose licence is unknown
3. no authored item is labelled a previous year question
4. no typeface facsimile is called an original handwritten answer
5. no story or ledger row is marked DONE or ACCEPTED; the builder reports DEV_DONE
6. no gloss, actor, consequence or case is deleted to shorten a paragraph
7. no drawing is added that would be true in another station
8. no sentence talks about the page, the build or the round
9. no exit code is reported that was not run, and no count without its command
10. nothing is pushed to the auditor's branch

STATE     implementor reports DEV_DONE for the batch; only Auditor 1 records ACCEPTED.
