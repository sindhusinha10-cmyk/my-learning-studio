# data/our-data/history - Checkpoint 2 notes

The parent `data/our-data/README.md` covers the general conventions (raw extraction,
backup rule, zero-dash invariant) but its locator rule is polity-specific (Laxmikanth:
index N = printed N+1). That rule does NOT hold for the history sources, so this file
records what was actually observed for them.

## Government of India Act 1858 (topic H1858)

- File: `h1858-gia-1858.json` (plus byte-identical copy under `data/our-data-backup/history/`).
- Source: `history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf` (879 pages).
- Printed page labels are read from the extracted running header line only; no index
  arithmetic is used. Observed pairs in this topic slice: index 212 = printed 182,
  index 213 = printed 183, index 537 = printed 507, index 555 = printed 525 (offset of -30
  in this region, reported as an observation, not applied as a rule).
- The role card path `subjects/history/resource/` does not exist here; resources live at
  `history/resource/modern/`.
- `history/resource/modern/B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` is an
  image-only scan: pypdf 7.1.1 extracts only a repeated Telegram watermark line from all
  616 pages and 0 keyword hits, so no Grover pages are included. See the
  `grover_status` and `deviation_note` fields in the JSON.
