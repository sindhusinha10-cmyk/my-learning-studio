# R2-065: Owner revised plan - lossless source intake to approved teaching book

Date: 2026-11-16
From: researcher2
To: chief, deepai-avd, deepai-legion, kilo, auditor3 via actual registered reviewer routing
Status: DOCUMENTED_OWNER_REQUEST_AND_IMPLEMENTATION_PROPOSAL; NOT completion, execution receipt or model availability proof
Supersedes conflicting pipeline suggestions, not historical evidence. Chief2 maintains this plan and linked decisions in one canonical Markdown location agreed with Chief. Do not make more competing plan copies.

## 1. What Owner wants, in order

1. Inspect selected books and finalize a book-wide TOC. Create chapter/topic/subtopic/heading skeletons, using a bounded AI coverage proposal to expose likely missing major topics. Show the skeletons in the existing webapp for Owner approval. Existing MH01..20 is a candidate, not independently accepted final TOC. Suggested additions are proposals, not permission to expand ModernHistory into unrelated periods.
2. Extract every selected book into a separate Markdown rendition, using text extraction and OCR where needed. Validate extraction, preserve original, and arrange exact source blocks under chapter/topic/subtopic/headings with book attribution. AI proposes WHERE text belongs, not replacement facts or prose. Existing suitable headings reused; new headings proposed with rationale and scope review. This is Step2 OurData, not final authored teaching.
3. Copy the complete validated OurData snapshot. Rewrite/rearrange into reason-first teacher-quality explanations, removing repetitive book labels from learner prose, while retaining private provenance. Validate that unique facts, qualifications, disagreements and teaching needs survive. This is Owner's revised Step3, not permission to skip a gap/research checkpoint needed before synthesis.
4. Prepare meaningful SVG visual explanations and contextual image briefs. Images appear inside SVG compositions; pure-vector flowcharts, maps, timelines etc need no compulsory raster. Show alternatives for important visual choices. Generate only authorized ready assets; independently check facts, clarity, accessibility, source rights and print.
5. Build one representative chapter end-to-end in the existing webapp, obtain Owner approval of teaching and visual treatment, then apply the approved method in parallel to remaining eligible chapters. Initial skeleton work and, after intake gate, independent book extraction can also be parallelized safely.

Owner also requested Chief2 start mixing existing repo material and creating SVG/images. Interpret this together with explicit source-validation-first and first-chapter approval: immediately inventory/link existing material and identify candidates; do not silently certify mixed drafts, produce large batches or bypass missing source/TOC gates. Chief must ask Owner if actual downstream production before those gates is desired. Preserve already-made artifacts as drafts.

## 2. Lossless placement: copy plus ledger, not destructive cut/paste

NEVER blank, truncate or consume the only extracted text file. Freeze original PDF and raw extraction, record SHA256 and backups, and test restoration before placement. Derived outputs and placement state are versioned. Source path movement is not validation.

Each source block needs stable blockID, sourceID+edition, source PDF SHA256, 1-based PDF sheet, observed printed page label if available, bounding box/order, kind (paragraph/table/caption/footnote/figure), extraction method/version, exact raw text and hash. OCR is a transcription hypothesis, not exact original wording until checked. Preserve page image references for verification; do not commit huge rendered page collections without storage plan.

AI returns a mapping of blockIDs to existing headingIDs, or a proposed heading with rationale/confidence. A deterministic Python renderer retrieves ORIGINAL block text by ID; AI does not regenerate the verbatim passage. Put book labels and locators into OurData. Separate exact source text, OCR corrections and editorial notes. Block segmentation is more reliable than PDF line wrapping.

Every block must have a disposition: PLACED, EXCLUDED_WITH_REASON, or UNRESOLVED. Exclusions like running header/blank/page number must be explicit and reversible. Store duplicate content as source evidence even if teaching later deduplicates. Cross-topic material has one canonical primary placement and linked additional uses; do not duplicate silently. Per-source remaining-work view becomes empty only when there are zero unresolved blocks and all exclusions have been reviewed, NOT when the immutable source text is blank.

Deterministic integrity checks:
- All extracted blockIDs present in ledger, no invented IDs, no silently missing blocks.
- Exact raw-text hashes preserved; each placed block resolves to existing approved heading and source.
- Every source block has exactly one primary disposition; additional links explicitly identified.
- Reconstruct placed+excluded blocks in SOURCE order and compare exact text/hashes with frozen extraction; account for every block.
- Separate semantic review verifies location, reading order, tables/figures, qualification/context and no misleading slicing. Hashes cannot prove those things.

## 3. Extraction frameworks: candidate stack, not yet benchmarked here

Python options: PyMuPDF or pypdf for text+metadata; pdfplumber for layout/table investigation; OCRmyPDF with Tesseract for local OCR/searchable derivatives; PaddleOCR or Docling for layout-aware recognition, reading order, tables and Markdown; Marker as another candidate subject to code/model license and resource review. Select via benchmark rather than install all. Availability, dependencies, model downloads, license, hardware and actual Hindi/English quality must be checked. OCRmyPDF/Tesseract may require system binaries, not pip alone. OCRmyPDF skip-text alone can miss scanned figures on otherwise textual pages; use region-level inspection where needed. PDF images include logos/backgrounds, so don't OCR every image blindly.

Hybrid per-page process: diagnose text readability/coverage and image regions; preserve usable text; OCR image-only pages or relevant regions; avoid duplicating text already extracted. Retain tables, captions, marginal notes, footnotes and meaningful figures. Page text count alone cannot detect loss. Diagrams/images contain information that text extraction cannot capture; retain original reference and explicit visual-description review status, never claim all information captured from OCR alone. Failed/encrypted pages remain blocked; no access bypass.

Run a small benchmark covering clean prose, two-up TamilNadu, garbled-font NCERT, Grover scan, Hindi MP material when legitimately supplied, a table and infographic. Compare page images against extraction for reading order, dates/names/numbers/negations/footnotes/table structure. Store corrections separately with reviewer and provenance. No framework gives automatic100percent semantic completeness. Full visual inspection or documented risk-based review is a separate assurance level; sampling must never be described as every-page validation.

## 4. Two different completeness checks

A. PDF-to-extraction completeness: every physical page accounted for, all meaningful regions represented or marked unresolved; verify against page images, including non-textual information. Extraction coverage metrics are diagnostics, not proof of fact fidelity. OCR omissions can pass downstream hashes.
B. Extraction-to-OurData completeness: exact block-ledger set/hash equality, explicit exclusions, zero unresolved placements and independent topic placement review. This proves accounting of extracted material, not that extraction captured the PDF correctly.
C. OurData-to-teaching completeness: exact equality cannot apply to a rewrite. Use a claim/qualification/disagreement coverage ledger linking original blocks to teaching passages and explicit deduplication/exclusion decisions. Independent factual, omission and pedagogical review is required; neither LLM rating nor word-count parity proves preservation.

## 5. Teaching synthesis and research must not fabricate

Preserve the earlier requirement for missing-fact, MP/context and dated-current-affairs planning, authorized research and a verified CompleteData snapshot BEFORE final teaching synthesis. Map Owner's revised labels to these gates explicitly, not silently drop research because numbering changed.

For each chapter: causal sequence and necessary context, chronology/geography, actors and institutions, mechanisms and consequences, essential exceptions, evidence and genuine differing interpretations. Natural structure, no forced phase/four-beat/ExamTrap system, no length/visual quotas or invented historical dialogue. History may read as a connected narrative but uncertain events remain uncertain. Economics may use clearly labeled fictional examples or sourced real cases; never present a fictional story as fact. Reuse approved existing teaching preferences and R2-031/earlier knowledge, link originals instead of pretending this brief captures every prior discussion.

Remove repeated book names from main teaching prose if Owner prefers, but never delete the underlying citations/rights record. Keep unobtrusive notes/source drawer and internal source-to-claim traceability. Primary records settle legal/event disputes where available; secondary books remain attributed evidence, not equal primary authorities. Preserve essential qualifications directly in teaching.

## 6. Visuals, alternatives, images and review

Kilo owns SVG composition unless actual Owner assigns otherwise. Auditor3 is requested ModernHistory image implementor by Owner; confirm actual actor/session and capabilities before dispatch. An image creator cannot independently accept own image. Chief handles actual authorized tool/API route and integration, independent researchers review facts/omissions, actual independent reviewer validates teaching/accessibility/print. Do not assume all named tools are distinct live sessions.

Useful forms: explanatory maps, synchronized timelines, cause/mechanism diagrams, actor/institution relationship diagrams, treaty/act comparisons, quantitative charts and grounded story scenes. Text remains accessible outside visual. Pure SVG is valid. Embedded raster must have source/license or generated-image disclosure, stable asset ID, responsive frame, meaningful alt/long text, readable labels and print treatment. Label reconstructed historical scenes. Images cannot serve as documentary proof.

For important visual improvements, present current/proposed or distinct explanatory alternatives with actual context and Owner decision. Do not create compulsory alternatives for every trivial element or force unnecessary images.

Owner mentions free Gemini credentials in a cfa folder: NOT permission to discover secrets. Do not search/read that folder for keys. Chief/Kilo must use an already approved configured route, or request authorized out-of-band setup. UI subscription/free chat/model availability does not establish image API access, free quota or upload permission. No paid fallback. Verify actual image generation capability; text-only models cannot generate images merely because they can write prompts.

A batch may contain up to20 DISTINCT detailed image briefs for user generation. Each brief describes ONE standalone image, with context, historical constraints, aspect ratio, composition and exclusions; never one collage/multi-image scene prompt claiming to yield20 separate files. If100images are genuinely needed, five numbered brief packets are possible, but image count follows approved teaching need, not quota. Track promptID/assetID, received file, selected verdict, composition use and revalidation. Do not promise tools can generate20images per request; actual platform limits control.

## 7. Roles and immediate bounded assignments

Chief1: create actual Markdown task prompts for (a) TOC/source coverage reconciliation, (b) chapter skeleton proposal tied to sources and missing-topic candidates, (c) extraction benchmark and block-ledger schema, and (d) independent validation. Assign supported available DeepAI sessions; show resulting skeletons in EXISTING webapp and correct stale hardcoded completion claims. Source-derived headings and external research suggestions must be labeled separately. Prompts/files/dispatch are not results.

Chief2: maintain ONE canonical merged plan plus linked progress/index, inventory existing artifacts, propose old/new directory taxonomy, source-of-truth paths and duplicate dispositions. Start with manifest/index, not physical mass moves. Old means preserved historical snapshot, not false/obsolete automatically; new means staged current work, not accepted. Move files only after reviewed plan, path/link/asset updates and recoverable snapshot, on assigned branch with Chief integration agreement. No gitignored secret files or huge raw data migration. Arrange existing source drafts and visuals without certifying or bulk rewriting them.

Legion/DeepAI: complete actual Step1 maps/skeleton proposal after Chief task assignment; then benchmark/extract authorized books after gate. AI proposes placement, deterministic code copies text. Actual free models provided/confirmed by Owner and verified by Chief, not assumed Haiku/Luna/DeepSeek availability. Distinct file ownership and supported sessions; no fake spawned agents or perpetual-monitoring claims.

Kilo: assess existing visual reuse and planned source-to-asset links; implementation after approved input/brief. Independent validators check non-author outputs and return actual findings. Preserve zero authored U+2013/U+2014, secrets/security rules, intake/backup/approval gates, bounded AVD operation and assigned-branch restrictions.

## 8. Proposed deliverable layout, subject to Chief integration

Use existing source folders unchanged. Derived artifacts need source extraction namespace (raw immutable extraction, per-book Markdown, page/block manifests and corrections), source-aligned backups, heading/skeleton registry, placement ledger, attributed OurData, verified CompleteData, teaching drafts, SVG/image briefs/assets and review decisions. These are conceptual namespaces, not instructions to create another parallel tree blindly. Reconcile existing data/modern-history, work/factory, history/book, subjects/history and webapp paths before selecting canonical locations. UI reads these records or deterministic exports; it must not become a second independent data store.

## 9. Acceptance and questions to settle with Owner

Owner approval needed on final TOC/skeleton, selected source inventory/scope, canonical UI/reader destination and approved pilot chapter. Source/rights/privacy must permit chosen extraction/transmission and eventual distribution. Full verbatim book dumps are private intake evidence where authorized, NOT an automatically publishable final book. Create original synthesis with citations instead of distributing copied copyrighted textbooks. Do not impose arbitrary25word quote limit as a universal legal clearance.

Expected first return from Chief/Chief2: ACK of actual assignment, links to single canonical plan/index, exact proposed TOC/skeleton and pending source list, existing webapp data-flow/preview status, extraction benchmark outcome if authorized/ready, blockers and next decision. Do not invent percentages. Step1 remains OPEN until actual whole-book mapping review/Owner gate disposition. This message documents the revised workflow; it does not mean tasks have started or been accepted.
