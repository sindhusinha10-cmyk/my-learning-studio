# 11. OCR and measurement register

## 1. Method

PDF identity used SHA 256 hashes.
Page counts used PyMuPDF.
Embedded text used PyMuPDF page text extraction.
Every extracted page carried a page marker.
DOCX text came from `word/document.xml`.
OCR used planner `tools/ocr_volume.py` at planner `f9f6cd8`.
OCR rendered pages at 160 dpi.
OCR used RapidOCR through ONNX Runtime.
The first OCR attempt failed on a system OpenCV library.
Headless OpenCV removed that failure.
The successful run wrote one line per page.
It flushed after every page.
The Basu long run was stopped after the Vision volume completed.
A separate targeted run then read Basu pages 4 to 20.

## 2. OCR outputs

| Output | Source pages | Page markers | Characters | Bytes | Words by split | Status |
|---|---:|---:|---:|---:|---:|---|
| `ocr-vision-governance-2021.txt` | 98 of 98 | 98 | 277,248 | 277,802 | 15,243 | Complete audit workspace output. |
| `ocr-basu-513.txt` | 1 to 20 of 513 | 20 | 36,503 | 36,532 | 4,421 | Targeted contents sample. |
| Planner `polity/corpus/ocr-basu.txt` | 248 of 248 | 248 | 686,575 | 688,515 | 96,839 | Complete on planner only. |

The Vision word count is depressed by collapsed spaces.
Character count is the safer completeness measure.
No page marker is missing from the Vision output.
No page marker is missing from planner Basu 248.
The Basu 513 sample has all pages from 1 to 20.
It must not be reported as a complete Basu OCR.

## 3. Audit workspace locations

The successful Vision OCR output sits at:

```text
/tmp/ocr-out/ocr-vision-governance-2021.txt
```

The Basu sample sits at:

```text
/tmp/ocr-out/ocr-basu-513.txt
```

Those paths are workspace evidence, not branch paths.
The planner corpus is the correct long term OCR home.
Transfer should happen by fixed file transfer or planner commit.
The auditor packet does not republish the full OCR text.
That choice avoids turning an audit folder into a text corpus.
It also respects the finder status of coaching material.

## 4. Reproduction commands

Run these commands in a checkout that holds the resource file.
Install the same Python packages first if the environment lacks them.

```bash
python3 tools/ocr_volume.py \
  "polity/resource/Polity  Governance 2021 in English (Vision IAS) (Vision IAS) (Z-Library).pdf" \
  polity/corpus/ocr-vision-governance-2021.txt \
  --dpi 160
```

```bash
python3 tools/ocr_volume.py \
  "polity/resource/Introduction To The Constitution Of India (Dr. Durga Das Basu) (z-library.sk, 1lib.sk, z-lib.sk).pdf" \
  polity/corpus/ocr-basu-513.txt \
  --dpi 160 \
  --pages 1-20
```

The planner branch holds `tools/ocr_volume.py`.
The fee branch does not hold that tool.
Run the commands on planner or transfer the tool by fixed commit.
Do not claim fee can reproduce OCR until the tool crosses.

## 5. Quality limits

Vision OCR drops many spaces.
It mixes columns on some pages.
It misreads punctuation and some proper names.
It remains strong for topic and page finding.
It is weak for quotation and exact numbers.
Basu OCR drops spaces and merges headings.
It remains strong for contents and term finding.
A verbatim block must be read from the page image.
An OCR derived number must be checked on the page.
Every OCR based research block should name the page.

## 6. Handwritten OCR refusal

The handwritten PDFs contain Hindi handwriting.
RapidOCR in this setup is not a Devanagari handwriting engine.
A sample produced only a few hundred bytes of largely unusable text.
The notes are not canonical authorities.
Full OCR would consume time without producing citable text.
Manual transcription is the only reliable route.
It should be commissioned only for a named extract.
No present chapter needs such an extract.

## 7. Legacy encoded Hindi text

The 550 page Hindi Constitution has a text layer.
Its extraction is not clean Unicode.
The output appears as mojibake in Latin tooling.
OCR is not the first repair.
Obtain the current official Hindi Constitution in Unicode.
Use the 2015 page image only for dated checks.
Record the real title in the resource manifest.

## 8. Measurement script

File `12-measure-shelf.py` measures PDF paths under a root.
It records hash, pages, size and embedded text volume.
It identifies exact duplicate hashes.
It writes page marked text for unique PDFs.
It writes one JSON index.
It does not judge authority.
It does not OCR image only pages.
Run it only against a shelf copy, not against production output.
Large extracted text belongs in a temporary audit directory.

Example:

```bash
python3 polity/audit/HANDWRITTEN-RESOURCE-CURRENT-AFFAIRS-AUDIT-01/12-measure-shelf.py \
  --resource-root polity/resource \
  --out-dir /tmp/booktext
```

## 9. Production measurement commands

Run fee measurements in a clean fee extraction.
Record the commit before the command output.

```bash
git rev-parse HEAD
python3 tools/byhand_check.py
python3 tools/station_words.py --all
python3 tools/check_render.py
python3 tools/book_status.py
```

`book_status.py` rewrites its generated status file.
Run it only where that rewrite is intended.
Its word definition differs from `station_words.py`.
Do not blend the two totals in one sentence.
`check_render.py` counts captioned rendered figures.
Generated status can count additional unnumbered drawn figures.
Name the counter beside every total.
