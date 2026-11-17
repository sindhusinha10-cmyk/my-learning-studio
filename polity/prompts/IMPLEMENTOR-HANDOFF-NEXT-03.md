# Implementor handoff N03: audit of 241f70e

**Issued by:** Auditor 1
**Implementor branch:** `arena/fee670f7-mp`
**Audited tip:** `241f70ec54707913e31570ec58ee4c9bb8c84f25`
**Auditor branch:** `arena/edcf8c4f-mp`
**Status:** bounded follow-up. This is not a chapter or book publication certification.

## 1. Status boundary

Auditor 1 inspected the exact target commit. Keep these scopes distinct:

- Earlier station-story decisions recorded in N03 remain `ACCEPTED` at their original scope. They are not full-station or chapter signoffs.
- Newly accepted Page 29c scopes are limited to `P-SV-067` carrier test, `P-RP03` table task, `P-RP06` marker task, and `P-RP01` paragraph-limit checks for s28-4, s28-5 and s28-6.
- The Implementor uses `DEV_DONE` only. Only Auditor 1 records `ACCEPTED` or `FINAL`.
- No full Page 29c station is accepted. The 650 word ceiling, figure accessibility and MD01 requirements remain open. Chapter 09 s9-11 and s9-12 accessibility repair is accepted, but both full stations exceed 650 words and legal fact checks remain open.
- Do not withhold any accepted station-story scope because of the 31 publisher-owned license-blocked image rows. Those rows remain Publisher-owned and separate.

The prior N03 decisions for Chapter 13 remain unchanged:

| Station | Auditor status | Scope |
|---|---|---|
| `s12-1` | `ACCEPTED`, preserved | Earlier accepted scope, not reopened. |
| `s12-4` | `ACCEPTED`, preserved | W2 static visual, `P-SV-018`. |
| `s12-10` | `ACCEPTED`, preserved | W8 arithmetic, `P-RP05-13-union-legislature-h-s12-10`. |
| `s12-12` | `ACCEPTED`, preserved | W2 static visual, `P-SV-019`. |
| `s12-13` | `ACCEPTED`, preserved | W2 visual and W8 seat-composition arithmetic, `P-SV-021` and `P-RP05-13-union-legislature-h-s12-13`. |
| `s12-15` | `ACCEPTED`, preserved | W8 arithmetic, `P-RP05-13-union-legislature-h-s12-15`. |
| `s12-17` | `ACCEPTED`, preserved | W2 static visual, `P-SV-020`. |
| `s12-18` | `ACCEPTED`, preserved | W2 static visual, `P-SV-022`. |

Chapter 09: `s9-11` and `s9-12` now have `ACCEPTED` status only for the title, description and linear-transcript repair. `s9-13` remains accepted only for its native table and nine-feature count. These are not full station signoffs.

Page 29c: `s28-4` has the accepted carrier test; the page has the accepted RP03 table and RP06 marker tasks; RP01 paragraph-limit tests are accepted separately for all three stations. Do not infer acceptance of the SVGs, the arithmetic duty at s28-5, the RP02 page requirement or any whole station.

## 2. Page 29c required work

Edit source and generator inputs, then rebuild. Do not hand-edit generated output as the only change. Canonical source: `polity/book/src/29c-mains-models.html`.

### 2.1 RP02 semantic lists

The audited page has 114 paragraphs and no `ul` or `ol` elements. The twelve-answer table closes RP03, not RP02.

At source line 18, replace the sentence beginning `The answer the court gave is that the limit is not a list but a test` with the following semantic list of the six examples already present:

```html
<p>The court describes the limit as a test, not a closed list. Among the features it has recognized are:</p>
<ul>
<li>free and fair elections</li>
<li>judicial review</li>
<li>separation of powers</li>
<li>federalism</li>
<li>secularism</li>
<li>dignity of the individual</li>
</ul>
```

At source line 208, replace the existing sentence on the three-part Article 21 restriction test with this ordered list. Preserve the Aadhaar 2018 reference:

```html
<p>The right is not absolute. The three questions applied to Aadhaar in 2018 are:</p>
<ol>
<li>Is the restriction prescribed by law?</li>
<li>Does it pursue a legitimate aim?</li>
<li>Is it proportionate?</li>
</ol>
```

A temporary built-page test of these two conversions returned 0 RP02 findings. Recheck sentence limits and station word counts after the edit.

### 2.2 RP05 worked calculation at s28-5

M-08, source lines 333 to 343, states the one-third constitutional floor and the State's 50 per cent reservation. RP05 still finds a countable rule with no worked sum.

Candidate insertion after the sentence about the State raising reservation to fifty per cent:

```html
<p>One third is 33 1/3 per cent. The difference is 50 - 33 1/3 = 16 2/3 percentage points.</p>
```

This clears RP05 in a temporary built-page test. Before treating it as verified book copy, open the primary legal texts for Article 243D and the current Madhya Pradesh Panchayat Raj and Gram Swaraj law, verify the 2006 amendment and current reservation rule, and cite exact sections and dates. Keep the constitutional floor distinct from the State rule.

### 2.3 Twelve static SVG sketches

The twelve openings are at source lines 22, 69, 110, 153, 214, 259, 298, 343, 391, 440, 485 and 524. Every sketch currently uses a `.fm-sketch` div rather than a figure. Every SVG has `role="img"` and `aria-label`, but lacks `<title>`, `<desc>` and a separate linear text twin. Each sketch has four text labels; MD01 requires at least six. SV01 flags s28-5 and s28-6. The four sketches in s28-4 have the same accessibility gap even though the station's native table satisfies the SV01 carrier test.

For each sketch:

1. Use a `<figure class="fm-sketch">` wrapper.
2. Add a unique SVG title and description, connected with `aria-labelledby` and unique IDs.
3. Add a separate readable linear text twin stating the same content and arrow order.
4. Add at least two meaningful labels derived from the existing answer and verified sources. Do not add decorative or invented labels.
5. Recheck type size, label bounds, print layout and the static-only restrictions after adding text.

M-08 pattern, using only the labels already present in its answer:

```html
<figure class="fm-sketch">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 144" role="img" aria-labelledby="fm-title-M08 fm-desc-M08">
<title id="fm-title-M08">M-08, women and panchayat resources</title>
<desc id="fm-desc-M08">Four nodes connected in order: Article 243D; one third raised to half; a second term; Article 243I money.</desc>
...
</svg>
<figcaption class="transcript">Read in order: Article 243D leads to the one-third floor and the State's 50 per cent reservation, then to a second term, then to Article 243I money.</figcaption>
</figure>
```

Use unique IDs for each SVG. Keep all diagrams static, inline and self-contained. Do not add JavaScript, WebGL, animation, external fonts, raster text, remote assets or interactive controls.

### 2.4 Station length and plate planning

The target contains 119 stations over 650 words according to the Implementor's return. For Page 29c, `station_words.py` reports s28-4 at 1,111 words, s28-5 at 913 and s28-6 at 948. The built-surface census reports 1,076, 971 and 1,012 using a different count method. Both agree that every Page 29c station is over 650.

The return says station splits shift plate slots and require the planner to redraw the station set and plate promises. Do not renumber or split ad hoc. Obtain an approved station map and plate-slot plan, then split at sentence boundaries without deleting facts, labels, word bands, source locators or the twelve-answer table. The same issue applies to Chapter 09 s9-11 and s9-12, currently 891 and 935 words.

Chapter 13 s12-1 was previously accepted and is not reopened. Before changing any previously accepted station map to enforce the 650 word ceiling, ask the Chief Architect how to reconcile the ceiling with the existing accepted scope. Other Chapter 13 counts above 650 in the audited target include s12-9 at 677, s12-10 at 682 and s12-13 at 1,046. Do not silently delete or alter an accepted scope.

## 3. Chapter 09 source checks

The accessibility repairs to `ch09-cases` and `ch09-routes-fork` are accepted. Factual and legal content remains outside that acceptance.

- Open the official judgment for the 25 November 2024 Preamble case before treating the ladder's `Balram Singh` label and holding as source-verified. The Implementor return says the item was carried from the earlier page and was not researched in this round.
- Open the Constitution text for Articles 3, 4 and 368 before treating the three-route description as source-verified. The Implementor return lists the operative article text as a source blocker.
- Keep exact legal locators in the Doubt Dossier. Do not cite an unopened source as checked.

## 4. Chapter 13 safeguards

Keep the fixed arithmetic unchanged:

- Lok Sabha: `524 + 19 = 543`.
- Rajya Sabha UT representation: `3 + 1 + 4 = 8`; present strength `225 + 8 + 12 = 245`.
- Madhya Pradesh: `19 + 4 + 6 = 29` Lok Sabha seats, 11 Rajya Sabha seats and 230 MLAs.

The N03 source note says the Representation of the People Act 1950 First Schedule was opened for the Lok Sabha allocation, but Article 330, the Fourth Schedule and the full Delimitation Order, 2008 were not opened. Do not expand the accepted source scope or replace the fixed user and Chief facts without a new primary-source review.

## 5. Required regression record and next return

After an approved source edit and rebuild, report exact commands, exit codes and results for:

```text
bash tools/run_all_gates.sh --no-write
python3 tools/print_probe.py --book polity/book
python3 tools/check_render.py --book polity/book
python3 tools/figcheck.py --strict
python3 tools/census_built_surface.py --check SV01
python3 tools/census_built_surface.py --check MD01
```

Also report RP02, RP05, RP06 and RP01 results by exact page and station. Preserve negative tests in temporary copies: delete the table and confirm SV01 and RP03 return; remove the trap marker and confirm RP06 returns; insert a 46-word paragraph and confirm RP01 returns for each affected station; remove an SVG title, description or transcript and confirm the relevant accessibility check catches the removal. Render and inspect all twelve Page 29c sketches after changes, including their text size and bounds.

Every chapter signoff must include its Doubt Dossier: verified claims and exact primary locators, unresolved claims, source limits, and any editorial decision that needs the Chief Architect. The target returns did not supply this signoff dossier. Do not call station or chapter signoff publication certification. There is no whole-book certification while blockers remain.

The 31 publisher-owned license-blocked image rows are not an Implementor station acceptance gate. Keep them separately marked Publisher-owned; do not use them to withhold the accepted scopes in Section 1.
