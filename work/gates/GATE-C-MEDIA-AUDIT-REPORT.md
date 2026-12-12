# Gate C Media Provenance Audit Report

Branch: `arena/deepai-master-factory`

Generated: 2026-12-12T15:39:35Z

This report is produced by a read only scan. It does not modify, move or delete any media file, and it does not sign any gate. No commit or push was made.

## Scope

- Roots scanned: `work/`, `assets/brand/`.
- Root not found (skipped): `paper new nov/media/`. This directory does not exist in this checkout, so it contributed zero files.
- Excluded directory names anywhere in the walk: `node_modules`, `.git`, `.venv`, `dist`, `screenshots`.
- Extensions included: png, jpg, jpeg, webp, svg (case insensitive).

## Method

- `sha256` is the SHA-256 of the file bytes. `file_size_bytes` is the byte length on disk.
- `dimensions_or_viewbox` is `WxH` read from the raster header (PNG IHDR, JPEG SOF, WEBP VP8/VP8L/VP8X) or the SVG `viewBox` (falling back to `width` x `height` when `viewBox` is absent).
- `svg_min_font_px` is the smallest `font-size` value in `px` found in the SVG text. `svg_min_font_px_below_12` flags any SVG whose smallest font is below 12px.
- `svg_xss_clean` is true when none of these appear: `<script`, inline `on*=` handlers, a `javascript:` URL, `<foreignObject`, `<iframe`/`<embed`/`<object`, a `data:text/html` payload, or an external `http(s)` `href`.
- `origin_classification` is inferred from the path, not from embedded metadata: paths under `assets/brand/` are `OWNER_ORIGINAL`; all other paths under `work/` are `GENERATED_INTERNAL`. No `PUBLIC_DOMAIN_GOV` or `NEEDS_OWNER_LICENSE` origin was evidenced in the scanned set.
- `license_status` is `VERIFIED` only for `OWNER_ORIGINAL` marks and for self contained internal vectors (xss clean SVGs), where the Owner is the sole rightsholder. Every raster file and any non clean SVG is `PENDING_OWNER_ATTESTATION`.

## Summary counts

- Total media files: **43**
- VERIFIED: **27**
- PENDING_OWNER_ATTESTATION: **16**
- Vector (SVG): 27. Raster (PNG/JPG/JPEG/WEBP): 16.
- SVG with smallest font below 12px: **0**
- SVG failing the XSS clean check: **0**

By origin classification:

- GENERATED_INTERNAL: 31
- OWNER_ORIGINAL: 12

By extension:

- .jpg: 1
- .png: 15
- .svg: 27

## Per file manifest

| relative_path | sha256 (12) | bytes | dims_or_viewBox | svg_min_font_px | xss_clean | origin | license |
| --- | --- | --- | --- | --- | --- | --- | --- |
| assets/brand/anshita_crest.svg | c3aa70d0fac0 | 4838 | viewBox=0 0 500 500 |  | yes | OWNER_ORIGINAL | VERIFIED |
| assets/brand/sinha-crest-classic.svg | 2cfb429467b8 | 42547 | viewBox=0 0 1000 1350 |  | yes | OWNER_ORIGINAL | VERIFIED |
| assets/brand/sinha-crest-ivory.svg | 3c120e58d552 | 42547 | viewBox=0 0 1000 1350 |  | yes | OWNER_ORIGINAL | VERIFIED |
| assets/brand/sinha-crest-maroon.svg | 6dcca88d623b | 42547 | viewBox=0 0 1000 1350 |  | yes | OWNER_ORIGINAL | VERIFIED |
| assets/brand/sinha-crest-royal-indigo.svg | 8d075bbbec13 | 42547 | viewBox=0 0 1000 1350 |  | yes | OWNER_ORIGINAL | VERIFIED |
| assets/brand/sinha_c2_emerald.svg | 290bc2e861f1 | 57480 | viewBox=0 0 1000 1020 |  | yes | OWNER_ORIGINAL | VERIFIED |
| assets/brand/sinha_c2_maroon.svg | fb1436a749d6 | 57480 | viewBox=0 0 1000 1020 |  | yes | OWNER_ORIGINAL | VERIFIED |
| assets/brand/sinha_c2_obsidian.svg | e47eaa0ffd71 | 57480 | viewBox=0 0 1000 1020 |  | yes | OWNER_ORIGINAL | VERIFIED |
| assets/brand/sinha_c2_white.svg | 8a11246735de | 57480 | viewBox=0 0 1000 1020 |  | yes | OWNER_ORIGINAL | VERIFIED |
| assets/brand/sinha_c5_faces_pure.svg | 10c366985329 | 15418 | viewBox=0 0 628 550 |  | yes | OWNER_ORIGINAL | VERIFIED |
| assets/brand/sinha_royal_c2_crest.svg | 25730830e9de | 57907 | viewBox=0 0 1000 1020 |  | yes | OWNER_ORIGINAL | VERIFIED |
| assets/brand/sinha_royal_c2_crest_gold.svg | e47eaa0ffd71 | 57480 | viewBox=0 0 1000 1020 |  | yes | OWNER_ORIGINAL | VERIFIED |
| work/duck-ai-image/sample-printing-press-workshop.jpg | d085e11cbf5b | 224072 | 1312x1199 |  |  | GENERATED_INTERNAL | PENDING_OWNER_ATTESTATION |
| work/researcher-2/chapter-phase-view/chapter-phase-overview.png | ffb40db38fb6 | 207207 | 1640x1730 |  |  | GENERATED_INTERNAL | PENDING_OWNER_ATTESTATION |
| work/researcher-2/end-to-end/evidence/economy-1280.png | c7b7c2e37feb | 1418843 | 1280x8078 |  |  | GENERATED_INTERNAL | PENDING_OWNER_ATTESTATION |
| work/researcher-2/end-to-end/evidence/economy-375.png | b9d62ddc2cd3 | 1447034 | 375x15309 |  |  | GENERATED_INTERNAL | PENDING_OWNER_ATTESTATION |
| work/researcher-2/end-to-end/evidence/geography-1280.png | 5b8bb3b7e5ab | 1327277 | 1280x7645 |  |  | GENERATED_INTERNAL | PENDING_OWNER_ATTESTATION |
| work/researcher-2/end-to-end/evidence/geography-375.png | 1e75d6992c21 | 1356812 | 375x14605 |  |  | GENERATED_INTERNAL | PENDING_OWNER_ATTESTATION |
| work/researcher-2/end-to-end/evidence/geography-visual-desktop.png | 7cc04d25d8df | 67556 | 820x595 |  |  | GENERATED_INTERNAL | PENDING_OWNER_ATTESTATION |
| work/researcher-2/end-to-end/evidence/history-1280.png | c993bdf30b4b | 1297293 | 1280x7471 |  |  | GENERATED_INTERNAL | PENDING_OWNER_ATTESTATION |
| work/researcher-2/end-to-end/evidence/history-375.png | a005d90a4d95 | 1305505 | 375x14197 |  |  | GENERATED_INTERNAL | PENDING_OWNER_ATTESTATION |
| work/researcher-2/end-to-end/evidence/language-1280.png | c5265bcf5ebc | 1385547 | 1280x8321 |  |  | GENERATED_INTERNAL | PENDING_OWNER_ATTESTATION |
| work/researcher-2/end-to-end/evidence/language-375.png | c19ecf1282c8 | 1385949 | 375x15392 |  |  | GENERATED_INTERNAL | PENDING_OWNER_ATTESTATION |
| work/researcher-2/end-to-end/evidence/polity-1280.png | ac948ec11ba5 | 1470834 | 1280x8307 |  |  | GENERATED_INTERNAL | PENDING_OWNER_ATTESTATION |
| work/researcher-2/end-to-end/evidence/polity-375.png | 1cf8785a0e74 | 1477615 | 375x15840 |  |  | GENERATED_INTERNAL | PENDING_OWNER_ATTESTATION |
| work/researcher-2/end-to-end/topics/economy/custom.svg | 634c9d3d7567 | 2132 | viewBox=0 0 1000 650 | 18 | yes | GENERATED_INTERNAL | VERIFIED |
| work/researcher-2/end-to-end/topics/economy/relationship.svg | 634c9d3d7567 | 2132 | viewBox=0 0 1000 650 | 18 | yes | GENERATED_INTERNAL | VERIFIED |
| work/researcher-2/end-to-end/topics/geography/custom.svg | 4fbb5be5c8b9 | 1504 | viewBox=0 0 1000 650 | 18 | yes | GENERATED_INTERNAL | VERIFIED |
| work/researcher-2/end-to-end/topics/geography/relationship.svg | 4fbb5be5c8b9 | 1504 | viewBox=0 0 1000 650 | 18 | yes | GENERATED_INTERNAL | VERIFIED |
| work/researcher-2/end-to-end/topics/history/custom.svg | 4f7913dac2bd | 2152 | viewBox=0 0 1000 650 | 18 | yes | GENERATED_INTERNAL | VERIFIED |
| work/researcher-2/end-to-end/topics/history/relationship.svg | 4f7913dac2bd | 2152 | viewBox=0 0 1000 650 | 18 | yes | GENERATED_INTERNAL | VERIFIED |
| work/researcher-2/end-to-end/topics/language/custom.svg | a9933c1447eb | 1633 | viewBox=0 0 1000 650 | 18 | yes | GENERATED_INTERNAL | VERIFIED |
| work/researcher-2/end-to-end/topics/language/relationship.svg | a9933c1447eb | 1633 | viewBox=0 0 1000 650 | 18 | yes | GENERATED_INTERNAL | VERIFIED |
| work/researcher-2/end-to-end/topics/polity/custom.svg | 4413949628b3 | 1978 | viewBox=0 0 1000 650 | 18 | yes | GENERATED_INTERNAL | VERIFIED |
| work/researcher-2/end-to-end/topics/polity/relationship.svg | 4413949628b3 | 1978 | viewBox=0 0 1000 650 | 18 | yes | GENERATED_INTERNAL | VERIFIED |
| work/researcher-2/knowledge-base/topics/history-1858/institutional-map.svg | 39918cda78d8 | 2607 | viewBox=0 0 960 650 |  | yes | GENERATED_INTERNAL | VERIFIED |
| work/researcher-2/knowledge-base/topics/polity-art136/leave-route.svg | ed7dae85fd70 | 3547 | viewBox=0 0 1080 820 |  | yes | GENERATED_INTERNAL | VERIFIED |
| work/sessions/2026-12-09-kilo-step1-plain-language-ui-assets/economy-step1.png | cee08af77181 | 133174 | 1440x1100 |  |  | GENERATED_INTERNAL | PENDING_OWNER_ATTESTATION |
| work/sessions/2026-12-09-kilo-step1-plain-language-ui-assets/modern-history-step1.png | f9c318f0b170 | 135793 | 1440x1100 |  |  | GENERATED_INTERNAL | PENDING_OWNER_ATTESTATION |
| work/sessions/2026-12-09-kilo-step1-plain-language-ui-assets/polity-step1-final.png | 6ef131651aa9 | 134028 | 1440x1100 |  |  | GENERATED_INTERNAL | PENDING_OWNER_ATTESTATION |
| work/subjects/current_affairs/current/ca_04_mp_governance_districts_river_interlinking_science/visuals/ken-betwa-link-cross-section.svg | 0d90e3e85465 | 7958 | viewBox=0 0 1000 540 |  | yes | GENERATED_INTERNAL | VERIFIED |
| work/subjects/current_affairs/current/ca_04_mp_governance_districts_river_interlinking_science/visuals/mp-district-evolution-1956-2026.svg | 7df56b90f985 | 20172 | viewBox=0 0 1000 575 |  | yes | GENERATED_INTERNAL | VERIFIED |
| work/topics/polity-art136/visuals/slp-decision-tree.svg | 169497110bd2 | 6180 | viewBox=0 0 760 560 |  | yes | GENERATED_INTERNAL | VERIFIED |

## Flagged SVGs

No SVG has a smallest font below 12px.

Every SVG passed the XSS clean check.

## Dash check

U+2013 count: 0. U+2014 count: 0 in GATE-C-MEDIA-AUDIT-REPORT.md; U+2013 count: 0. U+2014 count: 0 in MEDIA-PROVENANCE-MANIFEST.json. Total: 0.

## Limitations

- No media attestation record exists in the repository for any file, so license verification is a path and content rule, not a signed attestation. The Owner must still attest the 16 pending files.
- Raster files carry no embedded provenance. Screenshots of the studio UI and the Duck.ai generated illustration are grouped as `GENERATED_INTERNAL` by path. The Duck.ai file is documented in `work/duck-ai-image/STEPS.md`, which states it still needs a rights decision and must not be presented as a historical photograph.
- Origin is inferred from the path only. A file moved to another folder would be reclassified without its bytes changing.
- The scan is limited to `work/` and `assets/brand/`. Media inside the frontend build output, `node_modules`, or the not present `paper new nov/media/` root is out of scope by instruction.

## Verdict

GATE C: NOT SIGNED. 27 of 43 media files are VERIFIED and 16 are PENDING_OWNER_ATTESTATION. The gate stays open until the Owner attests the pending set. This report does not sign the gate.
