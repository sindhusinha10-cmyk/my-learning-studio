# S4 Technical Audit: Chapter H20 (Gandhian Era and Mass Movements)

Audit lane: Stream B, Technical Audit Agent S4. Scope: read-only audit of `history/book/src/20-gandhian-era-mass-movements.html` against siblings 16-19 and repo conventions. No source file was modified by this lane.

Tooling: all counts produced with Python 3 (`re` over UTF-8 decoded text) plus `git hash-object`.

---

## 0. Headline verdict

| Dimension | H20 current | Sibling benchmark (16/17 Stream A) | Status |
|---|---|---|---|
| Body prose volume | approx. 2,700 visible words for 1915-1942 (27 years) | 16: approx. 3,480 words for 1498-1857; 17: approx. 3,637 words for 1772-1857 | Far too thin |
| Stations | 6 | 16: 6, 17: 11 | Thin |
| Visual scaffolding | 1 inline SVG, 0 tables | 16: 2 SVG + 2 tables + 3 figures; 17: 3 SVG + 4 figures | Under-built |
| MP (Madhya Pradesh) content | 0 of 14 required tokens present | 16 and 17 both carry dedicated MP stations | Absent |
| Chronological bridge | Missing 1907-1915 | H19 ends 1907 | Critical gap |
| Zero-dash rule | 0 em-dash, 0 en-dash | siblings also 0 | Pass |
| Interactivity | 0 script tags, 0 inline handlers | siblings also 0 | Pass |
| Sector metadata | no `meta-strip`, no `source-strip` | 16/17 both have both | Missing |

Recommendation: H20 needs a rewrite, not a patch. Reuse the prose skeleton and the phase model, keep the good lines already present, add the 1907-1915 bridge station, add MP stations sourced from D2, and adopt the 16/17 head style plus meta and source strips.

---

## 1. Structural inventory

### 1.1 Tag counts (H20 draft)

| Element | Count |
|---|---|
| `<h1>` | 1 |
| `<h2>` | 6 |
| `<h3>` | 1 (inside `.mains` only) |
| `<h4>` | 0 |
| `<section>` | 7 (6 `class="station"` + 1 `class="mains"`) |
| `<svg>` | 1 |
| `<table>` | 0 |
| `<figure>` | 1 |
| `<figcaption>` | 1 |
| `<p>` | 62 |
| `<ul>` / `<li>` | 2 / 8 (both inside `.mains`) |
| `<script>` | 0 |
| File size | 30,302 bytes |

Block byte weights: head style block 2,915 bytes; header 433 bytes; figure/svg-wrap 7,173 bytes (of which inline SVG 6,872 bytes); `.sr-only visual-twin` 414 bytes; `.mains` block 3,779 bytes; station blocks 14,290 bytes combined.

### 1.2 Every h2 heading with approximate word count

Word counts are of the whole station block (all four phases plus station-id and heading) after tag stripping.

| # | id | Heading | Words | Bytes | Disposition |
|---|---|---|---|---|---|
| H2-1 | `h20-s1` | 1. Gandhi's Arrival and Early Local Satyagrahas | 319 | 2,734 | KEEP AND EXPAND |
| H2-2 | `h20-s2` | 2. Rowlatt Satyagraha, Jallianwala Bagh, and Hunter Committee | 263 | 2,306 | REWRITE (Hunter Committee error) |
| H2-3 | `h20-s3` | 3. Non-Cooperation Movement and Khilafat Agitation (1920-1922) | 252 | 2,286 | KEEP AND EXPAND |
| H2-4 | `h20-s4` | 4. Chauri Chaura Incident and the Swarajist Interlude | 274 | 2,397 | KEEP AND EXPAND |
| H2-5 | `h20-s5` | 5. Civil Disobedience Movement, Dandi March, and RTCs | 345 | 2,841 | KEEP AND EXPAND (best station) |
| H2-6 | `h20-s6` | 6. Quit India Movement (1942) and 'Do or Die' Mandate | 333 | 2,726 | KEEP AND CORRECT (age error) |
| H3-1 | (mains) | MPPSC Mains Answer Engineering: Gandhian Era and Mass Movements | (block total 3,779 bytes) | | KEEP, RESTRUCTURE |

Phase-level word counts (trigger / mechanism / outcome / trap):

| Station | trigger | mech | outcome | trap |
|---|---|---|---|---|
| h20-s1 | 51 | 201 | 24 | 27 |
| h20-s2 | 48 | 139 | 22 | 36 |
| h20-s3 | 32 | 147 | 24 | 33 |
| h20-s4 | 33 | 169 | 27 | 27 |
| h20-s5 | 56 | 210 | 30 | 31 |
| h20-s6 | 29 | 211 | 33 | 38 |

Observation: the Outcome and Exam Trap phases are uniformly short (22 to 38 words). Per AGENTS.md section 3 the four-phase model is mandatory, so this is compliant in form but thin in content. The mechanism phase is doing 55 to 70 percent of the work in each station, which is exactly where revision time should go.

### 1.3 Comparison of station weight with siblings

| Chapter | Stations | Words per station (min to max) |
|---|---|---|
| 16 | 6 | 446 to 687 |
| 17 | 11 | 210 to 554 |
| 18 | 6 | 215 to 301 |
| 19 | 6 | 246 to 307 |
| 20 | 6 | 252 to 345 |

H20 matches the 18/19 weight, and 18/19 are themselves thinner than the Stream A chapters 16/17. H20 covers 27 years in roughly the space of 18 (which covers roughly 1770-1920) and 19 (which covers 1885-1907), so it is under-weight by at least 40 percent.

---

## 2. Zero-dash compliance (U+2014 and U+2013)

Exact character counts, whole file including the inline SVG and the style block:

| File | U+2014 (em dash) | U+2013 (en dash) |
|---|---|---|
| 16-advent-europeans-expansion.html | 0 | 0 |
| 17-great-revolt-1857.html | 0 | 0 |
| 18-socio-religious-reform-movements.html | 0 | 0 |
| 19-early-nationalism-inc.html | 0 | 0 |
| 20-gandhian-era-mass-movements.html | 0 | 0 |

Result: H20 is compliant, and it is compliant in the same way as its siblings. The separator used in the kicker line and station-id lines is U+00B7 (middle dot), for example `Volume 2 · Modern India · Module H20`. Middle dot is not covered by the zero-dash rule and appears consistently in all five chapters. Hyphens are used for all ranges, for example 1915-1942 and 1920-1922. No rewriting of hyphens is required.

---

## 3. MP content presence

Case-sensitive literal counts inside the H20 draft:

| Token | Hits | Token | Hits |
|---|---|---|---|
| Charan | 0 | Gwalior | 0 |
| Paduka | 0 | Indore | 0 |
| Korku | 0 | Bhopal | 0 |
| Ghoda | 0 | Rewa | 0 |
| Dongri | 0 | Jabalpur | 0 |
| Jhabua | 0 | Mahakoshal | 0 |
| Betul | 0 | Chhindwara | 0 |
| Nimar | 0 | (Nimar repeated in the request: still 0) | 0 |

Supplementary sweep for other Madhya Pradesh place names, all 0: Malwa, Sindh, Bastar, Ujjain, Sagar, Damoh, Satna, Singrauli, Rajgarh, Shahdol, Narsinghpur, Mandla, Balaghat, Shajapur, Mandsaur, Dindori. Two hits for the substring `Dhar` come from `Dharasana` (Dharasana Salt Works, Gujarat), not from Dhar district.

Expected and confirmed: Madhya Pradesh content is entirely absent. This is a genuine gap, not a false negative, with one important caveat. The source intake already returned NOT_FOUND for every one of these terms in the local MP files, because `MP tribes unit 10.pdf` is a full-page raster scan with zero extractable text and `MP GK 05 _ Class Notes.pdf` is an economics deck whose only Jhabua hit is a modern poverty table. So the MP content cannot be inserted today from local files. The revised H20 must carry an explicit evidence-status note and must not convert an unverified lead into a stated fact. Any MP paragraph must be traceable to the D2 MP dossier with a VERIFIED marker, otherwise it stays out of the page.

---

## 4. Reusable content assessment

### 4.1 Sound and well written, keep as basis

- `h20-s5` (Civil Disobedience, Dandi March, RTCs), 2,841 bytes, 345 words. Best station in the chapter. The regional manifestations block (Vedaranyam under Rajagopalachari, Payyanur under Kelappan, Peshawar and the Garhwal Rifles under Chandra Singh Garhwali, Dharasana under Sarojini Naidu and Imam Saheb with Webb Miller's dispatch) is high value MPPSC content and needs no rewrite, only extension.
- `h20-s3` (Non-Cooperation and Khilafat), 2,286 bytes. The program pillars, the 15-member CWC, linguistic Provincial Congress Committees, the four-anna entry fee and the Tilak Swaraj Fund are all correct and exam-usable.
- `h20-s4` (Chauri Chaura and the Swarajist Interlude), 2,397 bytes. Bardoli resolution date and the Swaraj Party 42 of 101 seats in 1923 with Vithalbhai Patel as Speaker in 1925 are correct.
- `h20-s1` (Early local satyagrahas), 2,734 bytes. Champaran with Tinkathia at three twentieths, the 25 percent refund, and the Ahmedabad 35 percent award are correct. The 9 January 1915 Pravasi Bharatiya Divas detail is an MPPSC favourite and must survive revision.
- The `.mains` block, 3,779 bytes. The 3-marker, 5-marker and 11-marker ladder with the Struggle-Truce-Struggle blueprint is a reusable teaching device and matches the 18/19 structure.

### 4.2 Thin, template-y or factually soft, needs rewriting

- `h20-s2`, 2,306 bytes. Hunter Committee is described as having "whitewashed Dyer's actions as a mere 'error of judgment'". The Hunter report (March 1920) did censure Dyer and found the firing unjustified, even though the Indemnity Act barred prosecution. The current wording will lose marks. Also missing: Gandhi withdrew the Rowlatt satyagraha on 18 April 1919, the casualty figures should be given as a pair (379 dead and about 1,100 wounded official, about 1,000 killed and over 1,500 injured Congress estimate), and the dramatic fact that every elected Indian member of the Legislative Council voted against the Rowlatt Act, with Jinnah, Malaviya and Mazhar-ul-Haq resigning.
- `h20-s6`, 2,726 bytes. "73-year-old Matangini Hazra" is wrong. She was born in 1892 and killed in September 1942, so she was about 49. The sentence must be corrected. Also missing: the August 1942 princely-state parallel governments, the scale of arrests, and the "no Muslim League, Hindu Mahasabha or CPI support" trap line is good and should be kept.
- The whole chapter is template-shaped in the same way: identical phase labels, identical word rhythm, every Outcome phase a single flat sentence ending in "India" or period. Six consecutive stations read as one template instance six times. Each station needs one distinctive, locally coloured mechanism detail that cannot be lifted to another station.
- Only one visual exists for six stations, and it is a wide three-column comparison placed after station 2. AGENTS.md section 3 asks for explicit visual scaffolding per teaching unit. A revised H20 needs at least one figure per station or, at minimum, one figure per station group plus tables.
- `h20-s1` mislabels the Kheda campaign "Gandhi's First Non-Cooperation". This label is contested in the literature and is not in the verified claim set. Soften or drop it and rely on the sourced facts.
- No source attribution anywhere in the file. Chapter 16 and 17 close with a `footer class="source-strip"` naming canonical works. H20 has nothing, which is a compliance gap against AGENTS.md section 1.

### 4.3 Byte weight verdict

Roughly 70 percent of the prose in H20 is reusable as written. The single inline SVG (6,872 bytes, 23 percent of the file) is reusable and should be kept, since it is a good comparative triad. The 2,915-byte style block must be replaced with the richer 16/17 style, which is roughly 3,600 bytes.

---

## 5. CSS and print conventions

### 5.1 Class name sets (all `class="..."` values found in the file)

H20: `container`, `kicker`, `station`, `station-id`, `phase`, `phase-trigger`, `phase-mech`, `phase-outcome`, `phase-trap`, `phase-label`, `trigger-label`, `mech-label`, `outcome-label`, `trap-label`, `svg-wrap`, `sr-only`, `visual-twin`, `mains`, plus SVG-local `g-title`, `g-sub`, `g-hdr`, `g-lbl`, `g-txt`, `g-card`.

Comparison:

| Chapter | Class set difference versus H20 |
|---|---|
| 16 | Adds `meta-strip`, `source-strip`, `plate-wrap` |
| 17 | Adds `meta-strip`, `source-strip`, `plate-wrap`, `part-divider`, `rev-title`, `rev-sub`, `rev-hdr`, `rev-lbl`, `rev-txt`, `rev-txt-hi` |
| 18 | Same core as H20; SVG-local classes are `cat-title`, `main-hdr`, `box-hdr`, `box-body` instead of the `g-*` set |
| 19 | Same as 18 |
| 20 | Base set as above; SVG-local `g-*` set |

Core classes `station`, `station-id`, `phase`, `phase-*`, `phase-label`, `*-label`, `svg-wrap`, `sr-only`, `visual-twin`, `mains`, `container`, `kicker` are common to all five chapters, so H20 is not out of line on the phase model. The divergence is that H20 does not use the three Stream A sector conventions: `meta-strip` (syllabus anchor line inside `<header>`), `source-strip` (canonical attribution footer), and `plate-wrap` (external image plate figure).

### 5.2 Page-break rules

H20 head style declares `page-break-inside: avoid` on four rules:

```
.station  (page-break-inside: avoid)
.svg-wrap (page-break-inside: avoid)
table     (page-break-inside: avoid)
.mains    (page-break-inside: avoid)
```

Print media block:

```
@media print {
  body { background: #FFFFFF; color: #000000; }
  .station { border: 1px solid #666666; background: #FFFFFF; }
  th { background: #000000; color: #FFFFFF; }
}
```

Chapters 16 and 17 declare five `page-break-inside: avoid` rules, adding `figure.svg-wrap, figure.plate-wrap`, and their print block is stronger:

```
@media print {
  .station, .mains, figure.svg-wrap, figure.plate-wrap { border: 1px solid #666666; background: #FFFFFF; page-break-inside: avoid; }
  th { background: #1F2937; color: #FFFFFF; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
}
```

Chapters 18 and 19 use the four-rule variant, identical to H20. So H20 currently matches the thinner 18/19 pair, not the Stream A 16/17 print standard. Note the H20 print block omits `print-color-adjust: exact` on `th`, so header cells can drop their fill in print. Recommend adopting the 16/17 print block.

### 5.3 Typography conventions

- H20 uses `<b>` and `<i>` (62 `<b>`, 15 `<i>`).
- Chapters 16 and 17 use `<strong>` and `<em>` (0 `<b>`, 0 `<i>` in 16).
- Chapters 18 (41 `<b>`, 12 `<i>`) and 19 (44 `<b>`, 28 `<i>`) match H20.
- H20 has no `h4` styling and no `ul`/`ol`/`li` styling rules, although it does use a `<ul>` list inside `.mains`. 16 and 17 both style `h4` and `ul, ol, li`. The revised H20 should adopt those rules so the answer-engineering lists render with proper spacing.

### 5.4 Station id and anchor conventions

- H20 uses lowercase ids `h20-s1` to `h20-s6`, with no legacy anchor spans.
- 16 and 17 use uppercase ids `H16-S1` and additionally carry a legacy anchor `<span id="h16-s1"></span>` inside each station, so old deep links survive.
- 18 and 19 use lowercase ids `h18-s1`, `h19-s1` with no legacy spans.

H20 matches 18/19 here. If a rewritten H20 also wants the 18/19-era uppercase-plus-legacy-anchor pattern for downstream linking, that must be done consistently across the whole file, not partially.

---

## 6. JavaScript and interactivity

| File | `<script>` tags | Inline handlers (`onclick`, `onload`, `onmouseover`, `javascript:`) |
|---|---|---|
| 16-advent-europeans-expansion.html | 0 | 0 |
| 17-great-revolt-1857.html | 0 | 0 |
| 18-socio-religious-reform-movements.html | 0 | 0 |
| 19-early-nationalism-inc.html | 0 | 0 |
| 20-gandhian-era-mass-movements.html | 0 | 0 |

Verified by regex over the full files and by a separate grep for event-handler and `javascript:` patterns across all five files, which returned no matches. AGENTS.md section 0 book-only invariant is respected: every teaching page is static HTML with embedded CSS, renders fully with scripting disabled, and carries all content to print. The single `<style>` element inside the inline SVG is CSS, not script, and is used by chapters 18 and 19 in the same way.

---

## 7. Chronological boundary against H19

### 7.1 H19 h2 headings

`19-early-nationalism-inc.html` (h1: "Early Nationalism and the Indian National Congress (1885-1907)") contains:

1. Pre-Congress Political Associations and Safety Valve Controversy
2. The Moderate Phase (1885-1905): Constitutionalism and 3Ps
3. Economic Critique of Colonialism: Drain of Wealth
4. Rise of Militant Nationalism: Lal-Bal-Pal and Aurobindo
5. Partition of Bengal (1905) and the Swadeshi Movement
6. Surat Split (1907) and Colonial Repression

### 7.2 Where H19 ends

H19 ends at the Surat Split, December 1907. Its closing mains answer explicitly closes with the Moderates and Extremists as "the complementary prologue to the Gandhian mass era". H19 has no content at all on the decade that follows.

### 7.3 The 1907-1915 gap

H19 ends in 1907. H20's first station begins with Gandhi's return on 9 January 1915. The intervening eight years are unclaimed by both chapters. Under AGENTS.md section 4 and the H20 claim register, the bridge belongs to H20, and the material already logged in `H20-CLAIM-COVERAGE.tsv` supports it: the five new laws between 1907 and 1911 (H20-N-003), Tilak's 1908 conviction and 1914 release (H20-N-004, H20-N-005), the Defence of India Act of March 1915 (H20-N-006), the Ghadr party and the Komagata Maru (H20-N-008 to H20-N-011), Tilak's Home Rule League of April 1916 and Besant's of September 1916 (H20-N-012 to H20-N-014), the Lucknow session of December 1916 and the Lucknow Pact (H20-N-018 to H20-N-020), the Montagu declaration of 20 August 1917 (H20-N-021 to H20-N-023), and the Montford report and the Government of India Act 1919 with dyarchy (H20-N-024, H20-N-025).

Consequence for the rewrite: H20 must open with a new Station 0 (or Station H20-S1) covering 1907-1915 before the existing 1915-1942 stations, and the module title and kicker should reflect the widened span, for example "The Gandhian Era and Mass Movements (1907-1942)". Two ready asset files already exist in `image repo` for this bridge: `p09-1909-morley-minto.jpg` and `p10-1919-montford.jpg`; `p11-1927-simon-commission.jpg` serves the Civil Disobedience station. These are currently not copied into `history/assets/img/`, so the revised chapter will need either a copy step or an asset-generation request.

Other chapters that must not double-cover this window: H21 (revolutionary movements) covers the revolutionary stream, and H25 and H26 cover Madhya Pradesh dynasties and freedom fighters respectively. The Home Rule, Lucknow Pact and Act of 1919 material belongs to H20 and not to H21.

---

## 8. Baseline hashes for Stream A non-interference proof

Recorded before any H20 rewrite edit. Re-run these commands at the end of the Stream B lane and confirm identical values, which proves chapters 16 to 20 were not touched by this lane.

Git blob hashes (`git hash-object`):

| File | Git hash-object |
|---|---|
| history/book/src/16-advent-europeans-expansion.html | `6b54775314e8f86822c9b48442db7a2121870ea0` |
| history/book/src/17-great-revolt-1857.html | `2606b220e06ace2b76c28c0bae4e7598016472c7` |
| history/book/src/18-socio-religious-reform-movements.html | `17579d55798ca881eb09b7035825c3aa6cced86e` |
| history/book/src/19-early-nationalism-inc.html | `b1d2093f8a62afe45bddfc3898e01fee23d80647` |
| history/book/src/20-gandhian-era-mass-movements.html | `7c00135acff752126dcfbda80fb0432fbb19f116` |

SHA-256 of file bytes:

| File | SHA-256 |
|---|---|
| 16-advent-europeans-expansion.html | `0326a32c03c0fde0de902646220e86d33907a9963b789fba90f9bb8c8447c1e0` |
| 17-great-revolt-1857.html | `4f8b8a5d2f2ee20a7da7f659f25fe7d541cc1f842dc7bc532d3737d15e20117b` |
| 18-socio-religious-reform-movements.html | `75fa4d83a42e34adb03e497074434faa25ec0723e999c1147ce8b2c7c095d258` |
| 19-early-nationalism-inc.html | `e71a4bc565974c9ee502e18b6614b52df81479af69b9a9325bb88c5a754ce60d` |
| 20-gandhian-era-mass-movements.html | `9a4e0def3f265ce8da46737bf3fbfe13be63c197bf094c32c718573ce4671b22` |

Note for the lane owner: only `20-gandhian-era-mass-movements.html` is expected to change in Stream B. Hashes 16, 17, 18 and 19 must remain identical. The 18/19 hashes must also stay identical, since those are Stream A outputs that this lane only read.

---

## 9. Target HTML skeleton for a revised H20

Follow the Stream A pattern of chapters 16 and 17 (richest print and sector conventions), while keeping the phase model and kicker pattern already shared with 18, 19 and 20.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>H20: Modern India - The Gandhian Era and Mass Movements (1907-1942)</title>
<style>
  /* copy the 16/17 style block verbatim: body, .container, header, h1-h4,
     .kicker, .station, .station-id, .phase + four phase variants,
     .phase-label + four label colours, .svg-wrap, figure.svg-wrap and
     figure.plate-wrap, figcaption, svg and figure.plate-wrap img,
     table, caption, th/td, th, .mains, .mains h2, .mains h3,
     .meta-strip, .source-strip, .sr-only, and the @media print block
     with print-color-adjust: exact on th. */
</style>
</head>
<body>
<div class="container">
<header>
<p class="kicker">Volume 2 &middot; Modern India &middot; Module H20</p>
<h1>The Gandhian Era and Mass Movements (1907-1942)</h1>
<p>One paragraph orientation, roughly 60 to 90 words, naming the span from the
   1908-1915 repression and Home Rule agitation through the three nationwide
   mass movements to Quit India.</p>
<div class="meta-strip"><strong>Syllabus Anchor:</strong> MPPSC Mains GS Paper I Part A (Unit 4: National Movement in India, 1905-1947) | UPSC GS Paper I (Moderate to Extremist phase, mass movements).</div>
</header>

<p class="part-divider">Part I: The Interregnum 1907-1915 and the Return of Gandhi (Stations H20-S1 to H20-S3)</p>

<section class="station" id="H20-S1">
<span id="h20-s1"></span>
<p class="station-id">Station H20-S1 &middot; The 1907-1915 Bridge: Repression, Home Rule, and the Lucknow Pact</p>
<h2>1. The 1907-1915 Bridge: Repression, Home Rule Leagues and the Lucknow Pact</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>...</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>...</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>...</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>...</p>
</div>
</section>

<!-- repeat station blocks; keep <strong>/<em>, not <b>/<i> -->

<figure class="svg-wrap" id="fig-h20-timeline">
<svg ... role="img" aria-labelledby="...">...</svg>
<figcaption><strong>Figure H20.1:</strong> ...</figcaption>
</figure>
<div class="sr-only visual-twin">
<p>Accessible tabular summary of Figure H20.1: ...</p>
</div>

<figure class="plate-wrap" id="fig-h20-plate">
<img src="../../assets/img/h20-...jpg" alt="Period-accurate scene, no text in image">
<figcaption><strong>Plate H20.1:</strong> ...</figcaption>
</figure>

<table>
<caption>Chronology table: date, event, significance</caption>
<thead><tr><th>Date</th><th>Event</th><th>Significance</th></tr></thead>
<tbody><tr><td>...</td><td>...</td><td>...</td></tr></tbody>
</table>

<section class="mains">
<h2>MPPSC Mains Answer Engineering: Gandhian Era and Mass Movements</h2>
<h3>3-Marker: ...</h3>
<h3>5-Marker: ...</h3>
<h3>11-Marker: ...</h3>
</section>

<footer class="source-strip">
<strong>Canonical Attribution:</strong> Rajiv Ahir (<em>Spectrum: A Brief History of Modern India</em>), Bipan Chandra (<em>History of Modern India</em>, NCERT), Sumit Sarkar (<em>Modern India: The Making of a Nation</em>), and M. Laxmikanth (<em>Indian Polity</em>).
</footer>
</div>
</body>
</html>
```

Skeleton rules distilled:

1. Head: exactly one `<style>` block, no script, no external CSS, ending with the `@media print` block copied from 16/17.
2. Header: `p.kicker`, `h1`, one orientation `p`, then `div.meta-strip` with the syllabus anchor.
3. Station blocks: `<section class="station" id="H20-Sn">` with a legacy `<span id="h20-sn"></span>`, a `p.station-id`, an `h2` beginning with a number, then exactly four phase divs in the order trigger, mechanism, outcome, trap, each opening with a `p.phase-label` carrying the matching label class.
4. Figures: `figure.svg-wrap` for inline SVG, `figure.plate-wrap` for an image file, both with a `figcaption`, each followed by a `div.sr-only.visual-twin` that restates the figure content in prose for accessibility and print.
5. Tables: `table` with a `caption`, `thead` header row using `th`, and `tbody` rows; the stylesheet already prevents page breaks inside tables.
6. Mains block: `section.mains` with `h2` title and `h3` subheadings per marker count, then `ul` and `li` lists (the 16/17 stylesheet supplies list spacing).
7. Footer: `footer.source-strip` naming canonical works, closing the container.
8. Everything static: no script, no inline handlers, complete content without JavaScript, print-safe by construction.

---

## 10. Open items for the lane owner

1. Confirm whether the revised H20 adopts the 16/17 richer head style and the `meta-strip` plus `source-strip` conventions, or stays on the 18/19/20 lighter style. Recommendation: adopt the 16/17 pattern.
2. Confirm with research agent D2 which MP candidates are VERIFIED and therefore safe to enter the page, and which stay out. Any MP paragraph without a verified locator must not be written.
3. Confirm the station count for the rewrite: existing 6 plus the 1907-1915 bridge, plus at least one MP station, suggests 9 to 10 stations.
4. Confirm the decision to retitle the module to 1907-1942, since the bridge falls inside H20 by the chronology boundary rule.
5. Asset requests needed if plates are added: no Gandhi-era image exists in `image repo` yet; `p09-1909-morley-minto.jpg`, `p10-1919-montford.jpg` and `p11-1927-simon-commission.jpg` are available and relevant.
