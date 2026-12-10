# Step 0: real deterministic PDF-to-Markdown workspace

Status: implemented private preview, not an independently accepted corpus conversion. Later book stages are inactive. No generative AI, external API, credential or live Chief/DeepAI connection is used for this step. Local OCR uses recognition models, not a generative book-authoring agent.

## What the Owner can do

- See PDFs in explicitly configured source folders, with search and status filters.
- See whether this tool has a current generated MD, an inspected PDF with no MD, a running/queued job, an error or a changed/missing source.
- Click **Inspect PDF** for all-page inspection without conversion.
- Click **Inspect & generate MD** for inspection, verified original backup, native extraction/necessary OCR, ordered MD assembly and verified MD backup.
- Select English, Hindi or mixed Hindi/English and choose automatic local routing, Tesseract or RapidOCR.
- Select 1-4 actual OCR page processes per book; the server admits at most two book supervisor processes by default.
- Inspect actual page-worker PIDs, engine, state, elapsed time and errors under **Python jobs**. Top counters distinguish active book supervisors from OCR page processes.
- Preview actual output as safely escaped plain Markdown, download the complete file, inspect the page ledger and download its MD backup.
- Preserve previous job versions when retrying. A failed retry does not erase a previously successful artifact from the same source version.

No synthetic default books or timer-based completion are in the application. Test PDFs exist only in isolated temporary tests. The source inventory does not claim every book on an inaccessible external host is available.

## Routing, not merely image yes/no

The inspector reads every PDF page using pypdf and falls back to PDFium text where native text is weak. It counts reachable raster image objects, including inside form resources, without decoding them just to count them. Vector graphics are not raster objects.

Routes:
- **NATIVE:** sufficient plausible text with no raster images detected. Extract original text locally.
- **OCR:** little/suspect text, including scanned/vector-only or short repeated watermark-like layers. Render locally and run the selected qualified engine.
- **MIXED:** native text plus raster objects. Preserve native text, run full-page OCR and retain non-exact-matching OCR lines in an explicitly labelled additions section.
- **BLANK_CANDIDATE:** no native text and a near-white rendered page. Keep an explicit page marker requiring review, never silently omit it.
- **ERROR:** page could not be inspected. Preserve an error rather than declare it complete.

Mixed-page OCR additions are conservative, not a guaranteed layout-aware reconciliation. They can contain repeats, fragmented text or uncertain reading order. Raw native and OCR text remain separately available in private run storage. Do not treat this prototype as a checked table/map/figure converter or assert lossless fidelity. Text/reading-order heuristics can miss broken fonts or meaningful small scanned regions. All generated output is labelled GENERATED_UNREVIEWED. Printed page labels are unknown rather than guessed from a global offset.

## Backups and integrity

Conversion hashes the source, copies it to private content-addressed `backups/<source-sha256>/original.pdf`, verifies the copy and extracts from that snapshot. Originals are not edited or moved. Existing backup bytes are verified before reuse. Each run retains its own book.md (or partial.md), byte-identical MD backup and SHA-256 records. An incomplete output never becomes a complete book.md.

The Backups tab displays actual verification evidence, not a checkbox. Download verifies the MD hash. Catalog readiness also detects missing/changed output. Source size/mtime changes invalidate current MD readiness until a rescan/new conversion. This metadata check is not proof against a malicious actor preserving size/mtime; conversion itself hashes the full source. Backups on the same host protect against accidental changes, not host loss. External backup/restore policy is still separate.

Native-inspection-only does not create a backup because no conversion is performed. Conversion always backs up first, including a conversion that later fails OCR.

## Installing on the actual host

Use an approved user-space virtual environment; no administrator installation is required for the native path. Inspect package licenses and host constraints before redistributing the application or model files. No PyMuPDF dependency is required.

```sh
python -m venv .venv
# Activate the environment using the normal command for your shell.
python -m pip install -r "mppsc new nov/step0/requirements.txt"
```

Optional local English OCR, after authorization:

```sh
python -m pip install -r "mppsc new nov/step0/requirements-ocr-runtime.txt"
python -m pip install --no-deps rapidocr_onnxruntime==1.4.4
```

The optional package uses its bundled ONNX models. Workers do not download models at runtime. A missing dependency or failed engine import becomes a real error. The separate dependency installation avoids the headless-server libGL problem from GUI OpenCV; do not install conflicting cv2 distributions in a production virtualenv.

Tesseract is an alternative when already installed with the required language packs. The app lists actual `tesseract --list-langs` output. Hindi or Hindi+English requests require appropriate locally installed support. This sandbox has no Tesseract executable/Devanagari engine, so Hindi OCR correctly stops as unavailable; no English-only fallback is claimed. Installation of OS tools or new model packs is not performed by clicking conversion.

Automatic routing prefers qualified installed Tesseract, otherwise the local RapidOCR English route. It does not blindly run every engine on every page, conceal engine failures or use an online/paid fallback. Exact engine/model qualification and independent language-quality benchmarking are still required for production.

## Running

```sh
python "mppsc new nov/step0/server.py" --port 8088 \
  --source-root "mppsc new nov/sources/pdfs"
```

Repeat `--source-root` to add explicitly authorized existing corpus folders. Do not point at a whole home directory or a parent containing unrelated private documents. Paths are configured by the operator, not arbitrary browser input. The default source folder is the new project's private PDF folder. Existing repository resources may be indexed in place during preview; that does NOT claim they were copied into the new folder.

Default storage is `mppsc new nov/runtime/step0`, ignored by Git. Use `--storage` for an approved private persistent directory. Do not put it inside a public static folder. A storage lock prevents a second server from claiming the same database. Remove a stale lock only after verifying the old server and workers are actually stopped. Do not silently launch another writer after a crash.

The app binds 0.0.0.0 and uses same-origin relative APIs. Requests changing state need the page's same-origin token; cross-origin writes are rejected. Files are served only through registered job artifact IDs; no arbitrary filesystem endpoint or shell command input exists. Preview transcripts are capped at 750 KB; explicit downloads contain the full file.

Optional `STEP0_PASSWORD` enables HTTP Basic authentication with username `owner`; supply it through approved private host configuration, not chat or Git. Use TLS/reverse-proxy authentication on the real host. Without it, this is a trusted/private preview only, not a safe publicly exposed multi-user book server. The platform preview's access controls are not replaced by a claim of application-level authentication.

## Persistence, retries and limits

Atomic private JSON records persist the inventory, jobs and per-run state. This is deliberately a single-server local tool, not a distributed database. The scheduler starts bounded Python subprocesses, and each OCR book owns a bounded process pool. On POSIX, workers have process groups for shutdown/timeout cleanup. Windows process-tree cleanup still needs actual host verification; do not claim it was tested here.

Queued/working jobs found after restart are marked INTERRUPTED for reconciliation, not silently rerun. An explicit retry makes a new version; automatic page-cache resume is not implemented. A 30-minute per-book safety limit stops hung/overlong jobs while preserving evidence. No cancel button or arbitrary worker-command editor is exposed in this first slice. No timer advances content completion.

Existing MD files outside this tool are not automatically discovered or certified. The UI says **No tracked MD yet**, not that no transcript exists anywhere. Reconcile/import older canonical transcripts through verified manifests before treating this workspace as the entire corpus authority. The tool never silently adopts a same-name MD from another edition. Full host inventory/migration and prior-job ownership reconciliation remain Chief tasks.

## Executed tests

`PYTHONPATH=<approved dependency directory> python "mppsc new nov/step0/test_step0.py"`

Nine isolated tests passed: native extraction/order, source and MD backups, inspect-only behaviour, corrupt/encrypted PDFs, actual two-process English OCR, mixed/blank accounting, repeated watermark detection, unsupported Hindi errors, changed sources, output tampering, path/engine/worker validation, duplicate start, symlink exclusion, missing sources and restart reconciliation.

`PYTHONPATH=<dependencies> NODE_PATH=<approved browser dependencies> node "mppsc new nov/step0/test_browser.cjs"`

Actual Chromium passed book inventory, inspection, native conversion, real OCR process results, errors, backups, downloads, version retention, reload, same-origin protection and 390px no-page-overflow. Browser tests use authored temporary PDFs and temporary private state, not Owner sources or fabricated accepted book results. Optional screenshots use STEP0_SCREENSHOTS and remain ignored scratch files.

These are author-written functional tests, not independent corpus-fidelity, OCR language-quality, accessibility conformance or production acceptance. The Owner should inspect this Step 0 behaviour before we plan later stages.
