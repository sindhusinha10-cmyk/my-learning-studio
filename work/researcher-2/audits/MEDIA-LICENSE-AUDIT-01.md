# Media license and optional SVG audit 01

Lane: lane/researcher2-ui
Scope: work/researcher-2/ (media files only)
Date: 2026-12-11
Method: local file scan. No network access. No visual review of the raster files.

## Result

| Check | Result |
| --- | --- |
| Media files found | 24 (12 SVG, 12 PNG) |
| SVG with a script tag | 0 |
| SVG with an external href or xlink:href | 0 |
| SVG text below 12 px | 0 (smallest is 16 px) |
| SVG with a license or attribution marker | 0 of 12 |
| PNG with a sidecar license record | 0 of 12 |
| Third-party logo crop check | NOT RUN, needs a visual review |

## SVG files

All 12 files are local vector drawings. All have text nodes. All use font sizes of 16 px or 18 px, so the 12 px print floor is met. None load remote content. That makes them safe to embed, but not proven to be licensed.

The files do not record who made them, under which license, or where the facts come from. The optional SVG rule says an overlay must add teaching value. No file has that justification next to it.

- end-to-end/topics/economy/custom.svg
- end-to-end/topics/economy/relationship.svg
- end-to-end/topics/geography/custom.svg
- end-to-end/topics/geography/relationship.svg
- end-to-end/topics/history/custom.svg
- end-to-end/topics/history/relationship.svg
- end-to-end/topics/language/custom.svg
- end-to-end/topics/language/relationship.svg
- end-to-end/topics/polity/custom.svg
- end-to-end/topics/polity/relationship.svg
- knowledge-base/topics/history-1858/institutional-map.svg
- knowledge-base/topics/polity-art136/leave-route.svg

## Raster files

The 12 PNG files are evidence screenshots (end-to-end page captures at 1280 and 375 width, plus one phase overview). They have no license, author, or source record. A screenshot of this project is not third-party media, but the capture files still need a provenance entry.

The no logo crop rule cannot be checked from file data. A person must look at each image and confirm that no third-party logo is cut, covered, or redrawn.

## Verdict

- Font floor: PASS.
- SVG script and remote content safety: PASS.
- Media license compliance: FAIL. All 24 files have provenance NOT_RECORDED.
- Optional SVG teaching value: NOT PROVEN.
- Third-party logo crop rule: NOT CHECKED.

## Required actions before Gate C

1. Add a sidecar manifest for each media file with author, license, source_url, sha256, and license_verified.
2. Add a one-line teaching value note to each SVG overlay, or remove the overlay.
3. Run a visual crop review on the 12 PNG files and record the result.
