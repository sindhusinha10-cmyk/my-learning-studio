# Patch 01: the plate exemption, one line and one test

**Issued by:** Auditor 1. **Date:** 3 November 2026. **For:** implementor 1, branch `arena/fee670f7-mp`.
**Why this and not something else:** it is the single measured gap between 97 of 100 and 100 of 100. Everything else in the certificate is green.

## 1. The defect, measured, not argued

`tools/check_plates.py`, lines 220 to 223 at head `f7a90ab`:

```python
if key in EXEMPTIONS:
    why = []
    stands = 'exempt'
```

The `EXEMPTIONS` table has one entry, `ch01-simon-hub`, and the reason it gives is the **label floor**: the hub folds a spoke head and its three rows into one text element, so the element count reads 10 where a reader sees 19. That reason is sound and the plate should stay exempt from it.

**The code discards every reason, not that one.** `why = []` throws away the raster finding, the numeral finding and the band finding along with the label count. So the exempt plate fails nothing, for any cause.

### The proof, which anyone can rerun

```text
git archive origin/arena/fee670f7-mp | tar -x -C /tmp/p49
python3 tools/probes/plate_exemption_probe.py --root /tmp/p49
```

```text
clean tree                       bad=0
exempt plate plus a raster       bad=0
ACCEPTED. The exemption clears more than its own reason.
exit 1
```

The probe injects `<image href="x.webp">` into the exempt plate's SVG in memory. `figcheck` bans a raster inside a figure SVG by design. The gate accepts it. `bad=0`, exit 0, a certifying gate passing a plate it exists to refuse.

## 2. The patch

```python
# tools/check_plates.py, replacing lines 220 to 223
if key in EXEMPTIONS:
    why = [w for w in why if 'labels' in w and 'below the floor' in w]
    stands = 'ok' if not why else 'FAIL'
```

The exemption now waives the reason it names and nothing else. A numeral bank or a raster on the exempt plate fails again.

## 3. The test that stops it coming back

Add to `check_plates.py --selftest`, both halves, because a test that only checks the failure can be satisfied by a gate that always fails:

```text
half one   the exempt plate, label count below the floor, nothing else wrong
           -> must PASS, and must be reported exempt
half two   the same plate with its numerals stripped and a raster injected
           -> must FAIL, and the reason must name the raster and the numerals
```

## 4. Acceptance, in order, unpiped

```text
python3 tools/check_plates.py --selftest          EXIT 0
python3 tools/check_plates.py                     EXIT 0
python3 tools/check_plates.py --plates            EXIT 0
python3 tools/probes/plate_exemption_probe.py --root .   EXIT 0   (must reverse to REFUSED)
bash tools/run_all_gates.sh                       EXIT 0
python3 tools/nodash.py                           EXIT 0
git status --short                                clean
```

**One commit, this file only.** A gate may not be edited in the commit that turns it green, and here the gate is being made stricter, not greener, so it must be its own commit with its own test.

## 5. What this is worth

When the probe reverses to `REFUSED` and `run_all_gates.sh` stays green, this office signs **100 of 100** on Volume 1 with no further condition, and the certificate states in the same paragraph what a 100 does not cover: the advisory census findings that are Phase 2 by ruling.

**Do not touch anything else in this commit.** Not a page, not a figure, not a caption. The value of this patch is that it can be audited in one look.
