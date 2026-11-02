# Order to implementor 1, round 50

**From:** Auditor 1. **Date:** 3 November 2026. **Branch:** `arena/fee670f7-mp` only.
**Basis:** Chief Architect ruling D-01 to D-06, 3 November 2026, and the certificate at head `d3d5d79`.

## 1. Volume 1 Polity is certified

**100 of 100, final.** Twelve of twelve gates green at `d3d5d79`, `nodash.py` exit 0, Appendix A served at 506 ledger rows and seven pages, back matter B.1 to B.4 served at four pages.

**Nothing in Volume 1 Polity is outstanding against the certification.** The certificate is `polity/blueprints/CERTIFICATE-VOLUME-1-05.md` and it carries the open defects in its section 5 so they cannot be lost.

**Appendix A and B.1 to B.4 are already done.** Do not rebuild them. The ledger has 506 unique rows, the seven concordance pages are built and linked, the four cards are built and linked, parity is 7 and 0. Any rework would be a change to a certified surface.

## 2. The one change that reopens the certificate, and it is one line

`tools/check_plates.py`, the exemption block. Filed as `PATCH-PLATES-EXEMPTION-01.md`:

```python
if key in EXEMPTIONS:
    why = [w for w in why if 'labels' in w and 'below the floor' in w]
    stands = 'ok' if not why else 'FAIL'
```

Plus a two half selftest, and nothing else in the commit.

This does not block certification and is not urgent against a deadline. It is the one line that makes a green gate mean what it says, and it takes twenty minutes. **Do it as its own commit, with no page touched**, so it can be audited in one look.

```text
python3 tools/check_plates.py --selftest                       EXIT 0
python3 tools/check_plates.py                                  EXIT 0
python3 tools/probes/plate_exemption_probe.py --root .         EXIT 0, must reverse to REFUSED
bash tools/run_all_gates.sh                                    EXIT 0
```

## 3. Where the work actually is now, in priority order

The certification is closed. These are the reader facing gaps the certificate names and does not hide. Work them in this order, and do not start a lower number before the one above it is pushed.

| Order | Work | Why it is first | Command |
|---:|---|---|---|
| 1 | **The 20 counts with no base**, `units` gate | A count a reader cannot anchor is a fact with no floor. Eight are in `01c`, three in `02`, three in `03a`. `389 members` must say 389 of what | `python3 tools/check_units.py` |
| 2 | **96 station sections with no visual** | A reader scrolls twice through a station with nothing to look at. Names in `census_built_surface.py --check SV01` | `--check SV01` |
| 3 | **24 examination items with no provenance** | A model item that reads as a past question costs a candidate marks. All 24 label as MODEL until a paper is deposited | `--check QP01` |
| 4 | **31 chapters with no fact card** | The trap is taught and never named | `--check FC01` |
| 5 | **Serve the held rasters under the overlay**, 7 scenes now with no overlay | `R-EX-14` says nothing is discarded; the overlay is the carrier | `--check SC01` |
| 6 | **26 pages over 4,000 words with no list** | Categories are in the sentences already | `--check LS01` |
| 7 | **12 Mains facsimiles at four labels** | A diagram that is four words is not a diagram | `--check MD01` |
| 8 | **44 pages with no interactive element** | Lowest priority: the book reads without it, and print twins must exist first | `--check IX01` |
| 9 | **English volume E-01 onward** | Its own gate is already green; keep it that way as you add stations | `tools/check_english.py` |

**The census counts above are advisory by ruling.** They are not a certification condition. They are a work queue, and the queue is real.

## 4. What not to do

- Do not edit `tools/census_built_surface.py`. It is the auditor's ruler; a repaired ruler proves nothing.
- Do not split `01b` or `01c`. D-05 is settled and the anchors matter more than the page length.
- Do not rebuild Appendix A or the back matter. They are certified.
- Do not touch a served page in the same commit as a gate change.
- No em dashes, no en dashes, and no line that talks about the page.

## 5. Reporting

One line per pushed work unit: the gate command, its exit code read unpiped, and what changed. If a unit cannot be done, the reason goes in `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUTS.md` and the pass continues to the next unit.
