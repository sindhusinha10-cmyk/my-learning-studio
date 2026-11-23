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

## Divergences and remedies recorded by the extractor

- Edition divergence. This slice used `Spectrum_Modern_India_2020_Edition.pdf`. The
  evidence packet's registered SPECTRUM source is the different file
  `Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf` (revised and enlarged edition
  2017). The two are distinct artefacts with distinct hashes. A follow-up extraction
  against the packet's registered edition is required before any page locator here is
  treated as interchangeable with a packet locator.
- Grover requires OCR, not text extraction. An independent check by the orchestrating
  thread confirmed 4 page images on index 230 with a media box of 612.48 by 792.72 and a
  text layer carrying only the watermark. Reading Grover therefore needs an OCR pass
  (qwen3.5-ocr or an equivalent engine) over page crops, not plain pypdf.
- Independent verification. The orchestrating thread re-extracted index 212 directly from
  the PDF and confirmed the stored `raw_text` length and the first claim sample match the
  live extraction exactly.
