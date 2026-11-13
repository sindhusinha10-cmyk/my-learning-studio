# Cross corpus sync, 2026: how to apply

Six patches, one per chapter, against the Volume 2 and Volume 4 source trees as they stand on
`origin/main`. They were generated from that tree and checked with `patch -p1 --dry-run`, and all six apply
clean at the tip of `origin/main` on 22 October 2026.

The files they touch are **not in this branch**. `arena/fee670f7-mp` carries `polity/`, `english/`, `demo/`,
`work/`, `image repo/` and `tools/`, and carries no `economy/` and no `history/` directory at all, and no
builder for either volume. Adding the two volume trees here would have created a second, unbuildable copy of
two volumes whose build contracts live elsewhere, so the corrections are shipped as patches for the branches
that own the trees.

## Apply

```sh
git checkout <the branch that carries economy/ and history/>
git apply --check work/cross-corpus-2026/patches/*.patch
git apply        work/cross-corpus-2026/patches/*.patch
```

`patch -p1 < work/cross-corpus-2026/patches/<name>.patch` works as well.

Then rebuild each volume with its own builder and re-run its own gates. Nothing here changes a station
anchor, a figure id, a class name or a style block: every patch replaces or adds prose inside an existing
section.

## Contents

| Patch | Volume | What it does |
|---|---|---|
| `22-mp-welfare-dbt-schemes.patch` | 4 | Replaces the stale Ladli Behna paragraph with the 2023 to 2026 record |
| `19-mp-mandi-bhavantar-scheme.patch` | 4 | Corrects the 2017 description and adds the kharif 2025 operating data |
| `06-deficits-debt-fiscal-federalism.patch` | 4 | Adds the Sixteenth Finance Commission, its orders, dates and award |
| `16-external-sector-bop-forex.patch` | 4 | Adds the 2024 gold repatriation and the reserve composition |
| `17-great-revolt-1857.patch` | 2 | Corrects the Garha-Mandla entry and names the gazetteer record |
| `26-tribal-personalities-freedom.patch` | 2 | Removes three unverified details and restores the dated record |

Every patch is zero-dash: no em dash and no en dash was introduced, and the six files carried none before.

The reasoning, the sources, and the two facts that could not be opened are in
`CROSS-CORPUS-SYNC-RETURN-01.md`.
