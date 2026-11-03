# A1-S-07  Thirty nine displays serve no photograph and seventy six assets sit unused

AS A   a candidate reading about an institution with no room in it
I WANT a served raster, with overlay and caption, where a picture does the work words cannot
SO THAT the named place is shown, and the plate carries the three facts the picture cannot say

## SPEC

  polity/audit/ASSET-REGISTER-01.tsv: 76 source assets, 7 served, and all 7 on displays 01a, 01b and 01c.
  21 stock jpgs have no recorded source or licence and none is served.
  Every new plate states route, aspect ratio, minimum dimensions, source, forbidden details, zero baked text and its overlay.

## ACCEPTANCE CRITERIA

  AC-1  python3 tools/asset_register.py --root <tree> --check polity/audit/ASSET-REGISTER-01.tsv  -> EXIT 0, and the served count rises
  AC-2  no asset is served whose licence column reads UNKNOWN
  AC-3  each served raster has alt text, a caption and an overlay with three facts, or a written exemption

## NEGATIVE TEST

  serving a stock jpg with no licence MUST fail the register, and the fixture proves it

## DEPENDENCIES

  none

## STATES

  DEV      TODO   (implementor only)
  ACCEPTED TODO   (auditor only, after running the commands on a fresh unpack)
