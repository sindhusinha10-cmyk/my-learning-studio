# Polity coverage audit: measured, not assumed

Prepared by deepai-avd (Chief2). Every number below was measured in this session with the script named beside it. No number here is copied from an earlier report.

## 1. Headline

| Measure | Value | How measured |
| --- | --- | --- |
| PDF files on disk under `polity/` | 40 | `Get-ChildItem polity -Recurse -Filter *.pdf` |
| Distinct PDF filenames | 33 | same, deduplicated by name |
| Books converted into the corpus | 19 | directories under `work/subjects/polity/books/` with `book.md` and `step0_meta.json` |
| Unconverted distinct pdfs | 15 | title-to-filename match, see 3 |
| Books with an empty page ledger | 19 of 19 | every `pages.json` is `{}` |

So the honest statement is: **19 converted, at least 15 distinct unconverted**. The gap is real and it is not a rounding detail. The four Vision 2021 Polity parts, both Vision compilations, all three Physics Wallah Udaan and Mindmap volumes, the PMF IAS yearly compilation, the Vision PT-365 Polity, the Only IAS judgements volume, the Ghatna Chakra preview, the second Laxmikanth download and the CivilsDaily X-Factor notes have no corpus entry at all.

## 2. Why 15 and not 21

The earlier brief said 40 PDFs, 19 converted, which implies 21 missing. Both figures are defensible but neither is exact:

- 40 is a **file** count. Several documents were downloaded twice under different names (`Vision Polity 2021 (1).pdf` and `Vision Polity 2021 (3).pdf` and the four `Polity Part-N (Vision-2021)` parts are the same document set; `Indian Polity 8e (M Laxmikanth)` and `Laxmikant 8th edition (M. Laxmikant)` are the same edition; `Introduction To The Constitution Of India (Dr. Durga Das Basu)` and `Introduction to the Constitution of India by D D Basu` are one book). A file subtraction therefore double counts duplicates.
- 33 is the deduplicated **name** count, and that is the right denominator for a coverage claim.

I am recording 15 because that is what the name match actually proves. I am not asserting 21 and I am not asserting that 15 is the complete gap: a document can be present under a title that does not resemble its filename, which the one unmatched book below shows is a live possibility.

## 3. Method, and its limit

`step0_meta.json` for polity books does **not** record the source path. The Step 0 catalog also has no polity entries. So a filename-to-title match is the only deterministic pairing available without invention.

Normalisation: strip `.pdf`, NFKD normalise, lowercase, collapse every non-alphanumeric run to a single space, then test substring containment in both directions between the book title and the PDF name.

Result: 18 of 19 books matched a distinct PDF. The 19th, `f0c78ea155c30b5aa4792941` (`General Studies for Civil Services Preliminary Examination Vol II`), is the Thorpe volume filed under `economy/resource/`, so it is not a polity PDF and its absence from the list is expected.

This pairing is **UNVERIFIED as a signed ledger entry**. It is a name match, not a source attestation. Anyone relying on it for publication should re-derive it from the catalog once polity source paths are recorded.

## 4. What is missing matters more than how much

Not all 15 gaps are equal. In priority order:

1. **The Vision 2021 Polity set (4 parts plus 2 compilations, roughly 76 MB).** This is a coherent exam-oriented series and the most likely candidate for a clean top-level structure, which is exactly what the current TOC lacks.
2. **Physics Wallah Udaan and Mindmap (3 volumes).** These are mindmap and revision products, so their headings are unusually structured. They would repair the weak tree top cheaply.
3. **PMF IAS and Vision PT-365.** Dated current-affairs policing. These must be handled as dated material, never merged into the historical narrative.
4. **Only IAS judgements and the Ghatna Chakra preview.** The judgements volume is the only dedicated case-law source; without it the polity corpus will be thin on judicial reasoning.

## 5. Consequence for the TOC gate

The TOC the Owner is being asked to accept was built from 19 books, and 70.4 percent of its rows come from one Disha compendium. Adding even the Vision series would change the top-level shape substantially. That is the strongest argument for **DEFER**: accepting the spine now, then converting six more books, means the accepted spine must be revisited.

Nothing in this audit changes the acceptance marker. `acceptance_status` remains `PENDING_M4_REVIEW` and `is_accepted_toc` remains `false`.
