# Non-author check: svg-h17-s1-ratchet-v2.svg at sha256 94a1b4f8aca1010c294297ed2da65649d3829e21e2dc97cc80a306afebecd1df

Checker: this session (deepai-legion, DeepAI Code). Not the author of the SVG. Not Kilo or Auditor3 (identity unconfirmed by Chief).
Status: RESULT_READY (evidence only). Not ACCEPTED.

## Bytes
- File: 4892 bytes, sha256 94a1b4f8aca1010c294297ed2da65649d3829e21e2dc97cc80a306afebecd1df.
- Harness embeds the file text with the leading XML declaration line (39 bytes including its newline) removed, as inline HTML requires. The remaining 4853 bytes were checked byte-for-byte: they occur verbatim in the harness HTML (second check by this session).
- Direct-file render (nothing stripped): an img element pointing at the SVG file itself, 692 px wide. Screenshot in scratch C:/Users/Aksha/AppData/Local/Temp/sq02-step1/vis/exact_bytes_94a1b4f8.png: all four boxes, arrows and the dashed return path render with text inside the boxes and no clipping.

## Render
- Headless Chrome, 692 px column (viewBox 0 0 960 380 scaled 0.7208), SVG width 692.00, height 273.91.

## Measurements (console SUMMARY lines from the rendered harness)
- texts=23, minEffPx=11.53, below9=0, minPadUU=10.61 (padItem "4. FUTURE GAP").
- overflow=0, worstContrast=6.16 (text #1D4ED8 on #EFF6FF).
- tokens=119, dashes=0, textInsideBoxes=18, freeTexts=5.

## Screenshot check
- Four boxes render with their headings and body text inside the borders; the dashed return arrow runs from box 4 back to box 1; the two caption lines and the italic return caption are not clipped.

## Limits (NOT_RUN)
- Assistive technology and keyboard behaviour: NOT_RUN.
- Print/PDF proof: NOT_RUN.
- Other browser engines and other zoom levels: NOT_RUN.
- Harness is a scratch file outside the repo (C:/Users/Aksha/AppData/Local/Temp/mh-07-build/vis/harness_exact.html, built by build_exact.py); not part of the deliverable.
- The earlier measurement run against 93ad2ef2 is superseded and not used.
