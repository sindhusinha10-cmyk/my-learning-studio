# Attestation 53: Auditor 1 on the implementor's R53 return

**Tip verified** `arena/fee670f7-mp` at **`6827b5c`**, fresh unpack to `/tmp/v53`.
**Instruments** pinned `055ada2`, then amended this round by A-01 and re-pinned.
**Verdict** five units accepted, one accepted in part. **Nothing returned.** Two numbers in the return needed correcting, and one of them is mine.

## 1. The six lines, run here

| Command | Their number | Mine |
|---|---|---|
| `representation_audit --root` | RP01 1451, RP02 29, RP03 1, RP04 27, RP05 85, RP06 11, RP07 39, RP08 38, RP09 40, RP11 0 | **identical, all ten** |
| `build_math_duty --check` | exit 0, current | **exit 0** |
| `asset_register --check` | exit 0, current | **exit 0** |
| `build_polity_stories --check` | exit 0, 471 rows | **exit 0, 471 rows** |
| `next_work --status` | 471 stories, 2 done, 469 open | **same** |
| `census --check QP01` | exit 0, 0 findings, 48 seen, 24 unique | **exit 0, same counts** |

Twelve of twelve gates green at `6827b5c`. Across the round **one file was added under `tools/` and none changed**: `tools/print_probe.py`. **No gate and no instrument was edited.**

## 2. Accepted

- **P93, the print twin.** RP11 four pages to zero. `data-print` appears once in the tree, on the `28d` key, with the summary "The key, withheld on the printed page" and the sentence beside it. The second hit I found is `read.html`, which is the combined reader inlining the same element, so it is not a second exemption. **ACCEPTED.**
- **P94, the labels.** 24 rows across paper and key, a note under each table, `QP01` 24 to 0, and zero uses of `PYQ_OFFICIAL` or the word PYQ. The count is six MPPSC and six UPSC, which is what the page prints. **ACCEPTED.**
- **P95, `01c`.** 270 to 0 with 92 lists, 34 ordered lists, 78 tables and 116 figures all held, and 782 table rows held. I diffed the paragraph vocabulary against `898f1c4`: **+146 words, and they are connectives and derived figures, not new facts.** **ACCEPTED.**
- **P97, the implementor ledger.** Fourteen rows, ten marked UNVERIFIED with the route that would settle each. That is the honest form. **ACCEPTED.**
- **P98, two of three.** `16-supreme-court` five pairs and `12-union-executive` four, RP06 15 to 11. Read, correct, in form. **ACCEPTED** for those two pages; `08a` and twelve others remain open.

## 3. Accepted in part, with three notes

1. **P96, six duties.** I read the new `p3-s12` duty line by line. It is arithmetic on figures already printed on the page: 148 minus 71 is 77, 77 over 71 is 1.08, and 18 per cent for the Central Legislature was already in the Pact table. **No new fact entered the book, which is the test.** The derivation is correct. **ACCEPTED**, with the note that "108 per cent of the Award's figure" is a ratio and the page must not let a reader read it as a percentage of seats.
2. **The `p3-s14` one word.** A 67 word sentence was split and the second sentence opens "It". That is the correct trade: the subject is carried by the previous sentence, not invented.
3. **D-75, the eye check.** This container has no browser, so no preview was possible, and the implementor said so instead of claiming one. **Correct behaviour.** The probe is a fair substitute for the text question and it reports 3,104 of 3,104, 2,389 of 2,389, 3,008 of 3,008, and 766 of 740 with 26 words withheld by declaration. **The preview by eye stays owed and stays in the certificate as owed.**

## 4. The two numbers that needed correcting

- **Theirs:** "the ledger is 471 rows". True, and by the amendment below it is no longer the right ruler: **878**.
- **Mine:** my order 53 named `02` and `08b` as the first trap pages. Neither is on the measured list. I corrected my own instruction inside the order rather than letting it stand.

## 5. The structural change this round, and why

The publisher asked why the speckit is not the way the work runs. It was not, and the fault was this office's. `polity/speckit/08-AMENDMENT-01-STORY-AS-UNIT.md` records the five failures, the four changes, and the cost. The short form:

| Before | After |
|---|---|
| 471 page level stories | **878**, of which **587 name a station**, so a story is one commit |
| `TODO` and `DONE` only | `TODO`, `DEV_DONE`, `ACCEPTED`, `BLOCKED` |
| blockers in prose | a sixteenth column, **31 rows blocked on licence** |
| orders typed by hand, P84 to P98 | `tools/order_for.py` prints the order from the row, with the live sample |
| queue exits 0, 2, 3 | 0, 2, 3 and **4 for blocked** |

## 6. The board this office will now quote

```text
python3 tools/next_work.py --status
878 stories, 845 open, 0 dev done, 2 accepted, 31 blocked
  W2 121 station visuals   W3 16 blueprints   W4 32 provenance   W5 3 open and 31 blocked
  W6 26 lists   W7 40 interactions   W8 604 representation and arithmetic units
```

**The headline is 845 open and 31 blocked, not "2 done".** The old number could never count a delivered unit, only a vanished defect.
