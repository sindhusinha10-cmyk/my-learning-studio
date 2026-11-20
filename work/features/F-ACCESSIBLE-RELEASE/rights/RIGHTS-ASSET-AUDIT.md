# RIGHTS-ASSET-AUDIT (F-ACCESSIBLE-RELEASE / RIGHTS)

Audit worker: bounded review sub-agent. Branch: arena/deepai-master-factory. Date of scan: working tree as checked out at audit time. Read-only audit; no asset was modified, downloaded, or committed.

## 1. Totals summary

| Disposition | Count |
|---|---|
| DECLARED_CLEARED | 0 |
| INTERNAL_ONLY | 0 |
| GENERATED_IN_HOUSE | 17 |
| UNKNOWN_RIGHTS | 0 |
| NEEDS_OWNER_DECISION | 33 |
| **Total referenced asset rows** | **50** |
| **Total blocking (YES)** | **33** |

Blocking count: 33, after parent correction. No referenced asset names an external licensor, and none is a textbook scan or coaching PDF, so nothing here looks like a copied third party artifact. License or permission text was found NOWHERE in repository scope: no asset row carries DECLARED_CLEARED because no file in scope contains an actual license or permission statement. Seventeen rows are classified GENERATED_IN_HOUSE because the repository's own commits, manifests, and prompt specifications declare those assets as authored or generated inside this project, each row citing the exact text and locator opened. The remaining 33 rows, the 01-p plate batch, were first recorded as GENERATED_IN_HOUSE by the audit worker while its own evidence field said UNKNOWN. The parent session rejected that combination as self contradictory and downgraded those rows to NEEDS_OWNER_DECISION, because an in-repo conversion commit proves a conversion step and not a generation origin.

## 2. Method and scope

Scanned surfaces (74 HTML files):
- history/book/src/*.html (28 files)
- work/topics/history-modern/legion/staging-h20/h20-staging.html
- work/topics/history-modern/legion/staging-h21/h21-staging.html
- polity/book/*.html (44 files)

Extracted reference types (via `rights/_extract_refs.py`, raw output in `rights/_refs_raw.json`): img src, svg use href, link rel=stylesheet, object/embed, video/audio/source src and poster, CSS url() in inline style blocks and in linked CSS files, figure/figcaption attribution text.

Findings on surface structure:
- 52 img reference records resolving to 50 distinct local asset files. All 50 exist on disk; 0 missing; 0 external (http/https/data:) asset URLs; 0 remote stylesheets; 0 @font-face rules; 0 audio, video, object, or embed elements.
- The 1,000+ `url(...)` matches inside the HTML are internal SVG fragment references (for example `url(#ar-1)` in polity/book/read.html), not file or network targets.
- h20-staging.html references no external asset file at all: its figures are inline SVG (for example h20-staging.html:119, 404, 620; pattern fills such as `url(#hatch-h21-1)` at h21-staging.html:140 are internal).
- figcaption attribution text was reviewed in full (polity/book/read.html alone carries about 290 captions). Every caption is project-authored descriptive or exam-facing prose. No caption contains third-party attribution language such as "Photo:", "Source:", "Courtesy", "Credit:", or "scanned from".
- Repository-wide keyword sweep of the scanned surfaces and the four asset directories for license language found only prose usages of "license/licensed" describing the East India Company's trade licensing (for example polity/book/01a-historical-background.html:92 "It licensed; it did not direct."). That is chapter content, not asset licensing. No Creative Commons, public domain, Wikimedia, Shutterstock, or stock-source text was found in scope.

## 3. Ledger groups (see rights-ledger.tsv for all 50 rows with sha256)

| Group | Files | Type | Disposition | Provenance evidence (all text actually opened) |
|---|---|---|---|---|
| history/assets/svg/svg-h16-s1..s6 | 6 | svg | GENERATED_IN_HOUSE | Commit 709aa706 (Akshat Kumar Sinha): "feat(h16): commit comprehensive 1053-line visual pedagogy master architecture and trade routes map SVG"; .planning/phases/01-advent-europeans-expansion/01-VERIFICATION.md:15-20 logs each as "Vector SVG S1..S6 ... Valid XML, WCAG 2.1 AA, 0 dashes". Only external string inside the files is the XML namespace http://www.w3.org/2000/svg. |
| history/assets/svg/svg-h17-s1, s4 | 2 | svg | GENERATED_IN_HOUSE | Commit 0984cd22: "feat(h17): deliver full H17 SVG suite, H17 chapter HTML, and overnight trigger engine". |
| history/assets/img/h13-maratha-military-logistics.jpg | 1 | image (jpg) | GENERATED_IN_HOUSE, declaration only | history/prompts/CHIEF-ARCHITECT-HISTORY-RECONCILIATION-AND-MODERN-PLAN-01.md:146: "The 13 generated Flow AI historical paintings in `history/assets/img/` are mapped as follows" (item 7, line 152, names this file); image repo/downloaded_20261112/IMAGE-INVENTORY-MANIFEST.md:20 routes the raw generated-capture filename to this canonical name, with line 3 "Source Archive: [redacted local path]"; commit 6cace184: "feat(media): extract and integrate 28 Flow AI master educational images across all subjects". |
| polity/assets/img/01-i4, i5, i6, i7, i8, i9, i10, i11 (.webp) | 8 | image (webp) | GENERATED_IN_HOUSE | tools/figures_all.py:7 defines the SCENE token as "a generated illustration, with its fact caption" (line 565: "figure for a generated illustration"); polity/prompts/VISUAL-ASSET-MASTER-SPEC.md:24-31 table rows for each file plus lines 99, 117, 135, 154, 172 giving in-house REGENERATE prompts; polity/prompts/00-OMNI-COMPLETE-31-IMAGE-CATALOG.md:1 "OMNI FLOW (GOOGLE FLOW) COMPLETE 31-IMAGE MASTER CATALOG" and line 22 "Model: Nano Banana Pro". |
| polity/assets/img/01-p01..p33 (.webp) | 33 | image (webp) | NEEDS_OWNER_DECISION | Commit 03f82c62 body: "The plates in image repo/01 chapter are now assets. Converted to WebP at 1,200 pixels and 6.85 MB, filed as 01-pNN-slug.webp, registered in events_curated and figures_all"; the source stills in image repo/01 chapter use caption-plus-generation-timestamp filenames (for example "Santhal_assembly_at_Bhagnadih_20261025191954.jpg"); prompts/visual-catalog/MASTER-IMAGE-PROMPT-CATALOG-ALL-SUBJECTS.md:9: "Every prompt in this catalog is engineered for execution via Omni Flow, Midjourney v6, DALL-E 3, Stable Diffusion XL, or local generative models". |

Referenced_by locators, sha256, and per-row evidence are in rights-ledger.tsv (columns: asset_id, path, sha256, referenced_by, asset_type, provenance_declared, license_or_permission_declared, generated_content, disposition, blocking, evidence_locator).

## 4. Points the owner should be aware of (not blocking per audit rules, not legal conclusions)

1. No license or permission text exists anywhere in scope for any asset. The GENERATED_IN_HOUSE rows rest on the repository's own declarations and commits; repository presence is not license proof, and the auditor found no document that converts the AI-service output into a stated license.
2. The image generation is attributed in repo text to external services (Omni Flow / Google Flow / "Nano Banana Pro", prompts/visual-catalog line 9 also names Midjourney, DALL-E 3, Stable Diffusion XL). The terms of those services are NOT recorded in the repository. If publication requires documented rights for AI outputs, the owner should capture the service terms that were in force at generation time.
3. For the 33 01-p*.webp plates, the strongest record is the integration commit (in-repo conversion of team-owned stills). There is no per-image generation manifest for the image repo/01 chapter batch itself. generated_content is recorded as UNKNOWN for that group in the TSV, honestly: the evidence proves in-repo conversion and team custody, and the filename pattern matches a generation pipeline, but no opened script generated those source images.
4. tools/unzip_and_organize_images.py (opened) only extracts a local Downloads zip and routes files; it is custody evidence, not generation evidence. It was cited as such and not used to upgrade any row.
5. Fonts: no font files and no @font-face exist in the scanned surfaces; typography uses system font stacks (for example var(--sans), var(--serif) in polity/book/read.html; tools/figkit.py:31-35 names system stacks for its own output). No font-rights row was needed.
6. Asset directories contain many unreferenced files (image repo root jpgs, image repo/01 chapter and downloaded_20261112 raw batches, 12 of 13 history/assets/img jpgs, 9 of 17 history/assets/svg, extra polity/assets/img webp, and a mirrored webapp/public/assets/svg set). They are not published through the scanned surfaces, so they receive no ledger row; if another surface publishes them, they need the same trace.

## 5. Quotation rights (released HTML surfaces)

Scan covered all blockquote elements in the 74 files plus a quote-span length analysis of prose. The only long quoted extracts (about 60+ words) are verbatim statutory or constitutional text; no 60+ word extract from a modern copyrighted book, coaching compilation, or translation was found in scope.

| Locator | Words | What is quoted | Permitted-use question for the owner |
|---|---|---|---|
| polity/book/05-preamble.html:74 | 95 | Preamble of the Constitution of India, as amended by the 42nd Amendment | Reprinting official enacted Constitution text for a state-PSC textbook: confirm the owner's policy for reproducing Government of India official texts and that the wording matches the Gazette version. |
| polity/book/read.html:13018 | 95 | Same Preamble extract, duplicated in the reader compilation | Same question as above; also confirm the duplication is intentional. |
| polity/book/17-high-courts.html:225 | 95 | Article 217(1) as substituted by the Constitution (Fifteenth) Amendment Act, 1963 | Verbatim constitutional article: confirm official-text reproduction policy. |
| polity/book/17-high-courts.html:588 | 87 | Article 226(1) | Same. |
| polity/book/23-constitutional-bodies.html:488 | 100 | Article 317(1) | Same. |
| polity/book/22-uts-scheduled-tribal-areas.html:224 | 308 | Paragraph 5 of the Fifth Schedule (longest extract found anywhere) | Same, with extra care: this is the longest verbatim statute block in scope. |
| polity/book/22-uts-scheduled-tribal-areas.html:109 | 77 | Article 239AA(3)(a) proviso material | Same. |
| polity/book/21-local-government.html:203 | 71 | Article 243G | Same. |
| polity/book/01c-crown-and-transfer.html:2273 | 59 (borderline, listed for completeness) | Preamble to the Government of India Act 1919 (UK Parliament statute) | UK statute of this vintage: the owner should confirm how they wish to credit a UK parliamentary text (for example "Government of India Act 1919, preamble") versus leaving it unattributed as it currently stands. |

Shorter blockquotes (45 to 59 words: 17-high-courts.html:792; 21-local-government.html:113; 22-uts-scheduled-tribal-areas.html:290; 23-constitutional-bodies.html:135; 12-union-executive.html:217; 01c-crown-and-transfer.html:2273 vicinity) are likewise constitutional articles. 

Non-quotations checked and cleared of third-party content: h20-staging.html:787, 791, 792 contain quoted 64 to 110 word passages, but these are the project's own worked model answers (preceded in text by "What follows is a worked example of the reasoning, not a rubric"); polity 03b/03c discussion of Granville Austin's "seamless web" paraphrases and names the idea rather than quoting a book passage; history surfaces contain no blockquote elements; the Ashoka edict material in 05-mauryan-empire-ashoka-dhamma.html is short paraphrase with named canonical sources (SVG source note at line 228 names the Kangle translation as a consulted source, not a quoted passage). No Constituent Assembly Debates extract over 60 words was found in the scanned surfaces.

## 6. Explicit limits

What was NOT scanned, and why:
- .git internals (per instruction; only commit metadata via git log/show on the 5 audited asset-creation commits was read), node_modules (per instruction), and all dossier/resource PDFs, including the reference PDF trees under polity/resource and staging dossiers (per instruction).
- Surfaces outside the brief: book/, economy/, english/, subjects/, webapp HTML pages other than the referenced assets, demo/, architecture/, and the staging build/ directories were not parsed for asset references. Assets under "image repo/", history/assets/, polity/assets/, webapp/public/assets/ that are not referenced by the 74 scanned files were listed but not row-hashed; the four directory listings were used for context only.
- Individual webp/jpg byte content was not visually inspected; no image-analysis tool was used. Rights conclusions about embedded watermarks or logos in AI-generated pictures were NOT attempted.
- The external terms of service of Google Flow, "Omni Flow", Nano Banana Pro, Midjourney, DALL-E 3, or Stable Diffusion XL were not fetched (no downloads, no network evidence gathering was authorized).
- Inline SVG figures inside h20/h21 and polity pages were treated as published prose content, not as asset files, because they carry no external bytes; their text was reviewed for attribution only.

No legal opinion: this ledger records what the repository text does and does not say about provenance, license, permission, and quotation. It does not state whether any use is lawful, whether any license is implied, or whether any exception applies. Dispositions are evidence categories, not clearances. Declared-Cleared is zero precisely because no permission document exists in scope.

## 7. Machine-readable ledger

rights-ledger.tsv: 1 header + 50 rows, tab-separated, UTF-8, columns as in section 3. Extraction and build scripts retained for reproducibility: _extract_refs.py, _build_ledger.py, _refs_raw.json.
