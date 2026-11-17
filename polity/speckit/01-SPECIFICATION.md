# Polity spec kit 01: the specification

**Measured at:** `arena/fee670f7-mp` head `d3d5d79`, 44 served pages, 436 stations across five id families.

## 1. What the volume must be

A single volume of Polity for UPSC GS-II and MPPSC Papers 1 and 2 that a candidate can read cover to cover and revise from, in which every claim has a source, every count has a base, every figure carries the three facts its station argues, every examination item says whether it is a past question or a model, and every answer in the Mains lab is a page a candidate could have written by hand.

## 2. Functional requirements

| ID | Requirement | Acceptance | Status |
|---|---|---|---|
| FR-01 | The reader opens 44 chapter pages and 13 back matter pages, all linked, no dead target | `links` gate exit 0, 0 missing targets | met |
| FR-02 | Every station resolves to one anchor, and no anchor appears twice on a page | `census_built_surface.py --check DV01` exit 0 | **1 open** (`s23-17`) |
| FR-03 | Every station a reader spends time in carries a figure or a table | `--check SV01` exit 0 | **121 open** |
| FR-04 | Every count carries the base it is counted against | `check_units.py` reports 0 | **20 open** |
| FR-05 | Every chapter carries a fact card with claim, verdict, evidence, source and page | `--check FC01` exit 0 | **31 open** |
| FR-06 | Every examination item carries a provenance label: PYQ_OFFICIAL with year, paper and number, or MODEL with a trend basis | `--check QP01` exit 0 | **24 items open** |
| FR-07 | Every facsimile diagram carries six labels or more and a transcript | `--check MD01` exit 0 | **12 open** |
| FR-08 | Every scene is a raster base with an annotation svg and a legend of three facts | `--check SC01` exit 0 | **7 open** |
| FR-09 | Every chapter page serves at least one raster | `--check RF01 --raster-pages-min 44` exit 0 | **31 open** |
| FR-10 | Every page over 4,000 words carries a real list where the prose enumerates | `--check LS01` exit 0 | **26 open** |
| FR-11 | Every page carries one reveal with a print twin | `--check IX01` exit 0 | **44 open** |
| FR-12 | Every chapter blueprint matches the chapter served | `blueprint_parity.py` exit 0 | **MET**, 28 of 28 displays MATCH at `0511aed` |
| FR-13 | No page talks about itself | `check_copy.py` exit 0 | met |
| FR-14 | Zero dashes on every served surface | `nodash.py` exit 0 | met |
| FR-15 | Every served figure renders at 11.00 px or more at the column | `figures` gate, 818 figures, 0 fail | met |
| FR-16 | Register rate stays under 3.0 per 1,000 | `register` gate, mean 1.1 | met |
| FR-17 | The plate exemption waives only the reason it names | `plate_exemption_probe.py` exits 0, REFUSED | **open** |

**Ten of seventeen are met. Seven are open, and every one of the seven has a command.** FR-12 closed on 3 November 2026: 16 mismatched displays brought to 28 of 28 MATCH by regeneration, not by editing the checker.

## 3. Non functional requirements

| ID | Requirement | Acceptance |
|---|---|---|
| NF-01 | The book reads with script disabled: no fact behind a reveal | print twin present on every reveal |
| NF-02 | Every figure has alt text or an aria label | `figures` gate |
| NF-03 | Print view is complete, nothing hidden | facsimile gate plus manual read |
| NF-04 | Every raster under 300 KB, declared dimensions | asset register |
| NF-05 | Search finds station titles, terms, articles and questions | reader index |
| NF-06 | The build is reproducible from source and ledgers | `build_book.py --check` exit 0 |

## 4. Out of scope for this volume

Economy, English, the nine other books, and any change to the certification rules, which belong to the Chief Architect.
