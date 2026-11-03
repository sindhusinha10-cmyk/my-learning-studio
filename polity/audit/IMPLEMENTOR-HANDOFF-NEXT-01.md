# Implementor handoff: first validated W2 and W8 pair

**Queue source:** existing ledger in the latest implementor tree, `arena/fee670f7-mp` at `87d2b0138ad13ac47329ff8ccc4109d36fb4997d`.
**Scope:** one W2 station visual and its same-station W8 arithmetic story. No new ledger is created or edited. No W7 interaction row is assigned.

## Current measured position

1. `bash tools/run_all_gates.sh --no-write` exited 0: twelve of twelve gates passed on the fresh implementor archive.
2. `python3 tools/print_probe.py --book polity/book` exited 0.
3. Auditor run `python3 tools/census_built_surface.py --root /tmp/impl-87d2b/polity/book --check SV01 --json` exited 1 and reported 71 findings. W2 has 71 open rows in the current implementor ledger.
4. The existing implementor ledger also contains 40 W7 interaction rows. They are outside the authorized Book Only queue and are not part of this handoff.

## Why this pair

The queue-generated Display 12 order (`order_for.py --milestone 12`) places this pair first. The planner blueprint file is not present in the implementor archive, so the needed spec and generation prompt are included below rather than treating that path as available there:

- `P-SV-017`, W2, `13-union-legislature.html`, station `s12-1`, Composition.
- `P-RP05-13-union-legislature-h-s12-1`, W8, arithmetic, the same station.

The station's own text says the current Rajya Sabha membership is 225 state members, 8 union territory members and 12 nominated members, for a total of 245. This is a source-supported sum: `225 + 8 + 12 = 245`. Use the values and labels exactly as printed there. Do not import a generic worked example from another station or infer a population share that this station does not state.

A prior raw D-6 selector pair for Article 16 was not selected: its station is about reservation while its registered arithmetic duty describes a Finance Commission money share. Pairing by station ID alone is not enough. For every later D-6 pair, check that the source text, visual job and worked example genuinely match before assignment.

## Implementor work order

1. Add one static, self-contained 4:3 SVG matrix inside station `s12-1`. Use `viewBox="0 0 900 675"`. Compare the two Houses with source-based rows for composition, election, tenure and powers. Use connectors only where the source states a relationship.
2. Move at least three claims already stated in this station onto the matrix, while keeping the prose. Use only the current built station for labels, numbers and relationships. Put the source locator in a small bottom strip. Use at least 24 px title text and 20 px body labels at the declared viewBox. Preserve reading order in SVG groups and include the same full text in a linear transcript.
3. Complete the same station's W8 RP05 worked sum with a rule, derivation, example and common error. Use the in-source composition sum above. If RP05 cannot be satisfied without adding an unsupported fact, return that conflict as a proposal instead of inventing data.
4. Use SVG `<title>` and `<desc>` first, readable visible labels, white background, black or dark navy text, one high contrast accent and generous print margins. No JavaScript, interaction, animation, remote asset, external font, embedded raster text, generated faces, seals, silhouettes or decorative flags.
5. The planner blueprint carries the required image-generation prompt for an optional supporting illustration; it is repeated below for access. Keep it as prompt text. Do not bake labels or numbers into a generated raster and do not add an image dependency.
6. Keep the work limited to these two existing story IDs. Do not change the ledger, mark either story ACCEPTED, add PYQs, or work on a W7 item. Report `DEV_DONE` only after self-checks.

## W2 image-generation prompt from the blueprint

This is supporting-illustration guidance only. The complete teaching object is the labelled SVG; a raster image is not required for acceptance.

> Make a static 2D editorial plate for an Indian polity textbook, aspect ratio 4:3. Subject: Composition. Use a Matrix layout, a legible grid with rows for source distinctions and columns for exact tests or consequences. Depict only elements directly named by station `s12-1`. Do not add invented numbers, letters or labels. Use a white background, black or dark navy line work, one high contrast amber or teal accent, large simple shapes and generous print margins. Typeset the learning labels and every exact value in the companion SVG, not in a raster. No generated faces, seals, silhouettes, decorative flags, interactivity, animation, JavaScript or external image dependency.

## Queue acceptance carried by the two stories

**W2, `P-SV-017`**

- Today: 577 words in station `s12-1`, with no figure, table or image.
- Acceptance: the station carries its static figure and the SV01 result no longer includes `13-union-legislature.html`, station `s12-1`.
- Negative check: remove the figure from that station and confirm SV01 reports that station again.

**W8, `P-RP05-13-union-legislature-h-s12-1`**

- Today: RP05 reports one finding for Composition: countable rule, no worked sum.
- Acceptance: RP05 reports no finding for this station and no other RP05 unit has regressed.
- Negative check: remove the worked line and confirm RP05 reports the station again.

The implementor tree does not carry the auditor-only `census_built_surface.py` and `representation_audit.py` instruments. If either tool is unavailable in the implementor environment, do not claim its exit. Return the changed files and the exact self-test commands that were actually run. Auditor 1 will run the station-scoped instruments against the submitted tree and make any acceptance decision.

## Next sequence

After this pair returns `DEV_DONE`, generate the next order from the current queue again. Select the next same-station W2 and W8 pair only after checking source-to-duty fit. Keep the 40 W7 rows excluded. Publisher evidence for asset provenance and official PYQs remains a separate dependency; this handoff does not claim it complete.

## Pasteable implementor prompt

```text
Implement only these two existing queue stories from the latest tree: P-SV-017 (W2) and P-RP05-13-union-legislature-h-s12-1 (W8), both at 13-union-legislature.html, station s12-1, Composition. Add a static, self-contained 4:3 matrix SVG with viewBox="0 0 900 675", comparing the two Houses with source-based rows for composition, election, tenure and powers. Use SVG title and description first, at least 24 px title text and 20 px body labels, a source locator, readable visible labels, a linear transcript, white background, black or dark navy text, one high contrast accent and generous print margins. Move at least three claims already stated in s12-1 onto the plate and keep the prose. Use connectors only where the source states a relationship. For the worked sum, use only the composition stated in that station: 225 state members + 8 union territory members + 12 nominated members = 245 Rajya Sabha members. Keep labels and categories exactly as the source gives them. Do not import an example from another station, infer an unstated population share, add researched facts, or write a research block. If a valid RP05 worked sum cannot be made from the station's own text, return that conflict as a proposal instead of inventing data. The supporting image-generation prompt is: Make a static 2D editorial plate for an Indian polity textbook, aspect ratio 4:3. Subject: Composition. Use a Matrix layout, a legible grid with rows for source distinctions and columns for exact tests or consequences. Depict only elements directly named by station s12-1. Do not add invented numbers, letters or labels. Use a white background, black or dark navy line work, one high contrast amber or teal accent, large simple shapes and generous print margins. Typeset labels and every exact value in the companion SVG, not in a raster. No generated faces, seals, silhouettes, decorative flags, interactivity, animation, JavaScript or external image dependency. Keep this as prompt text only; do not generate or embed a raster. Do not edit the ledger, do not touch W7 interaction rows, and do not mark anything ACCEPTED. Report DEV_DONE only for work whose actual self-tests you ran. Auditor 1 will perform the station-scoped census and RP05 checks and decide acceptance after rendered-size review.
```
