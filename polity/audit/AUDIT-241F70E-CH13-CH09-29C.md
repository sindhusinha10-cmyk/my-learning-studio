# Auditor 1 report: commit 241f70e

**Audit date:** 2026-11-06
**Implementor branch:** `arena/fee670f7-mp`
**Audited commit:** `241f70ec54707913e31570ec58ee4c9bb8c84f25`
**Auditor branch:** `arena/edcf8c4f-mp`
**Scope:** Chapter 13 (`13-union-legislature.html`), Chapter 09 (`10-amendment-basic-structure.html`), and Page 29c (`29c-mains-models.html`). This is not a chapter or book publication certification.

## 1. Disposition

I inspected the specified Implementor commit from a read-only archive, ran its gates and targeted audits, and rendered and visually inspected every inline SVG on the three named pages. Several earlier story-level decisions remain `ACCEPTED`, and three Page 29c story checks are newly accepted within their stated scope. These decisions do not amount to whole-station signoff.

**No new whole-station or chapter signoff is entered.** The latest Implementor returns do not contain a station-by-station signoff with a Doubt Dossier. Also, the stations noted below exceed the active 650 word ceiling, some source claims remain unverified against primary text, and Page 29c has open structure and representation findings. Earlier accepted story scopes are preserved, not revoked.

`ACCEPTED` below is Auditor 1 status for the named story or repair only. The Implementor's status remains `DEV_DONE`; the Implementor must not write `ACCEPTED` or `FINAL`.

## 2. Audit commands and results

Commands were run against `/tmp/audit-241f70e`, the archive of the exact target commit, unless a temporary negative-test copy is named. All inline SVGs were rendered and visually inspected by slug: 18 on Chapter 13, 8 on Chapter 09 and 12 on Page 29c. The Page 29c sketches are legible at render size; their wrapper, title, description, transcript and label-count defects are structural, not a failure to draw.

| Check | Result |
|---|---|
| `bash tools/run_all_gates.sh --no-write` | Exit 0, 12 of 12 GREEN. Figures: 818 pass, 0 fail. Chapters: 29 pass. Gap gate: 36 treated, 0 partial, 0 absent, 0 unmeasured. Parity: 7 rules, 0 findings. Markers: none in 46 built pages. Numbering: pass. Keys: 30 keyed answers and 12 mains items, 0 disagreements. Image ledger: references resolve. Plate context and plate checks: pass. Dashes: none on served surfaces. |
| `python3 tools/print_probe.py --book polity/book` | Exit 0, 0 lost text. 61 intentionally withheld units remain on `28d-prelims-mocks.html` and `book/read.html`. |
| `python3 tools/nodash.py` | Exit 0, served surfaces clean. |
| `python3 tools/check_render.py --book /tmp/audit-241f70e/polity/book` | Exit 0, 401 figures, 12,388 text runs, 0 below 11.00 px, 0 unmeasured. Page width read from page rules on 42 of 42 content pages. |
| `python3 tools/figcheck.py --strict --root /tmp/audit-241f70e/polity/book` | Exit 0, 818 figures pass, 0 fail. |
| `python3 tools/census_built_surface.py --root /tmp/audit-241f70e/polity/book --check SV01 --json` | Exit 1 for whole-book findings. Page 29c has findings at `s28-5` and `s28-6`; `s28-4` has a table carrier and no SV01 finding. |
| `python3 tools/census_built_surface.py --root /tmp/audit-241f70e/polity/book --check MD01 --json` | Exit 1, 12 Page 29c sketches each have 4 labels against a 6-label floor. |
| Targeted `representation_audit.py` against page 13 and page 10 | RP01, RP02, RP03, RP04, RP05, RP06 and RP09 each return 0 findings on each page. |
| Targeted `representation_audit.py` against Page 29c | RP01, RP03, RP04, RP06 and RP09 return 0 findings. RP02 returns 1 page finding: 114 paragraphs, 0 semantic lists. RP05 returns 1 finding at `s28-5`, M-08: `countable rule, no worked sum`. |
| Temporary negative tests for Page 29c | Removing the s28-4 table restores SV01 and RP03 findings. Removing the M-12 `The trap` marker restores one RP06 finding. Inserting a 46-word paragraph restores one RP01 finding independently at each of s28-4, s28-5 and s28-6. |
| Temporary candidate patch tests | Adding the proposed M-08 calculation below clears RP05 at s28-5. Converting the two enumerations described in Section 4 to semantic lists clears RP02. Wrapping the `.fm-sketch` SVGs as figures is the required structural direction for SV01, but it does not by itself close accessibility or label-count findings. |

The gate summary also reports 2 counts without a base on 42 pages under `UNIT CHECK`; this is informational to the gate and did not make it fail. It is retained as a whole-book caveat, not misrepresented as a clean unit census.

The Auditor page filter requires an exact page filename. Earlier page-number arguments that returned whole-book findings were not used for the targeted results above.

## 3. Accepted story scopes

### Chapter 13

The following Auditor 1 decisions from handoff N03 are carried forward at their original scope after rerunning the target page checks. They are not new whole-station signoffs.

| Station | Status | Accepted scope |
|---|---|---|
| `s12-1` | `ACCEPTED`, preserved | Previously accepted scope. Not reopened. |
| `s12-4` | `ACCEPTED`, preserved | W2 static visual, `P-SV-018`. |
| `s12-10` | `ACCEPTED`, preserved | W8 worked arithmetic, `P-RP05-13-union-legislature-h-s12-10`. |
| `s12-12` | `ACCEPTED`, preserved | W2 static visual, `P-SV-019`. |
| `s12-13` | `ACCEPTED`, preserved | W2 visual and W8 seat-composition arithmetic, `P-SV-021` and `P-RP05-13-union-legislature-h-s12-13`. The current phrase `about 5.3 per cent` is a one-decimal rounding of 29 out of 543. This scope does not certify the uncited legal detail noted below. |
| `s12-15` | `ACCEPTED`, preserved | W8 worked arithmetic, `P-RP05-13-union-legislature-h-s12-15`. |
| `s12-17` | `ACCEPTED`, preserved | W2 static visual, `P-SV-020`. |
| `s12-18` | `ACCEPTED`, preserved | W2 static visual, `P-SV-022`. |

The fixed arithmetic remains: `524 + 19 = 543`; `3 + 1 + 4 = 8`; `225 + 8 + 12 = 245`; and for Madhya Pradesh `19 + 4 + 6 = 29`, with 11 Rajya Sabha seats and 230 MLAs. No license-blocked image is a condition of these station-story decisions.

### Chapter 09

| Station | Status | Accepted scope |
|---|---|---|
| `s9-11`, slug `ch09-cases` | `ACCEPTED`, accessibility repair only | The served SVG now has title, description, aria label and an adjacent ordered linear transcript. This closes the specific repair required by N03. It does not approve the legal accuracy of every case capsule. |
| `s9-12`, slug `ch09-routes-fork` | `ACCEPTED`, accessibility repair only | The served SVG now has title, description, aria label and an adjacent linear transcript. This closes the specific repair required by N03. It does not approve the unverified Article 3, 4 and 368 route claims. |
| `s9-13` | `ACCEPTED`, preserved | Native HTML table of nine held features and the count `5 + 1 + 2 + 1 = 9`, as recorded in N03. |

For `s9-11` and `s9-12`, the accessibility repair is accepted as a discrete story. The full station is not accepted: `station_words.py` reports 891 and 935 words respectively, above 650, and no new station signoff or Doubt Dossier was supplied.

The name `Balram Singh` and the 25 November 2024 holding appear in the updated ladder. No primary judgment was opened during this audit. The Implementor's Chapter 09 return says this item was carried from the earlier page and was not researched in this round. It remains outside the accepted factual scope.

### Page 29c

| Unit | Status | Evidence and scope |
|---|---|---|
| `s28-4`, `P-SV-067` | `ACCEPTED`, carrier test only | The station has the native HTML twelve-answer table, and baseline SV01 has no finding for it. In a temporary copy, removing that table restores SV01 at `s28-4`. This does not close the sketch accessibility or MD01 work. |
| Page 29c, `P-RP03` | `ACCEPTED`, table task only | Twelve data rows and six columns were independently counted. The target returns 0 RP03 findings; removing the table in a temporary copy restores one RP03 finding. |
| Page 29c, `P-RP06` | `ACCEPTED`, marker task only | The M-12 exam-trap paragraph is present and the target returns 0 RP06 findings. Removing its `The trap` marker in a temporary copy restores one RP06 finding. |
| `s28-4`, `s28-5`, `s28-6`, `P-RP01` | `ACCEPTED`, paragraph-limit task only | Each station returns 0 RP01 findings. A temporary 46-word paragraph restores one finding independently at each station. This is not acceptance of the station word ceiling. |

No full Page 29c station is accepted. The three stations exceed 650 words and still have open requirements described below.

## 4. Page 29c defects and concrete patch recommendations

Canonical source: `polity/book/src/29c-mains-models.html` in the audited tree. Edit source and generator inputs as appropriate, then rebuild. Do not patch generated HTML only.

### 4.1 RP02: no semantic lists

Target finding: one page-level RP02 finding, 114 paragraphs and 0 `ul` or `ol` elements. The twelve-answer table does not satisfy this list requirement.

At source line 18, replace the sentence beginning `The answer the court gave is that the limit is not a list but a test` with a semantic list made only from those six examples already named there. Candidate patch:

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

At source line 208, replace the existing three-part sentence on the Article 21 restriction test with the following ordered list, preserving the existing Aadhaar 2018 reference:

```html
<p>The right is not absolute. The three questions applied to Aadhaar in 2018 are:</p>
<ol>
<li>Is the restriction prescribed by law?</li>
<li>Does it pursue a legitimate aim?</li>
<li>Is it proportionate?</li>
</ol>
```

A temporary built-page test using these two conversions returned 0 RP02 findings. Before use, check that the lists remain inside the correct answer and that sentence and word limits still pass.

### 4.2 RP05: M-08 countable rule has no worked sum

Target location: `s28-5`, the M-08 answer, source lines 333 to 343. The text states the constitutional one-third floor and the State's 50 per cent reservation, but gives no operation and result.

Candidate insertion immediately after the sentence about Madhya Pradesh raising the reservation to fifty per cent:

```html
<p>One third is 33 1/3 per cent. The difference is 50 - 33 1/3 = 16 2/3 percentage points.</p>
```

This candidate clears RP05 in a temporary built-page test. Before accepting it as book copy, verify the State amendment and the applicable current reservation rule against the primary legal text, cite exact sections and dates, and preserve the distinction between a constitutional minimum and a State rule.

### 4.3 SV01 and accessibility: twelve `.fm-sketch` SVGs

All twelve SVG sketches are in `<div class="fm-sketch">` wrappers, not `<figure>` elements. Their SVGs have `role="img"` and `aria-label`, but none has `<title>` or `<desc>`, and none has a separate linear text twin. The census therefore flags `s28-5` and `s28-6` even though their drawings are visible. The four sketches in `s28-4` have the same SVG accessibility gap, although the answer table gives that station a separate census carrier.

The twelve opening locations in `polity/book/src/29c-mains-models.html` are lines 22, 69, 110, 153, 214, 259, 298, 343, 391, 440, 485 and 524. Each closes as `</svg></div>` on the corresponding answer segment. Each has four SVG text labels; MD01 reports 12 findings against its six-label floor.

For each sketch, change the wrapper to a figure and give the SVG a unique title and description. Add a visible linear text twin that states the same labels and arrow order. Example pattern for M-08, using unique IDs and the facts already on the page:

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

Apply the same structure to all twelve; do not reuse IDs. Add at least two meaningful, source-backed labels to each four-label sketch to meet the current six-label MD01 floor. Do not add filler labels. Re-measure the smallest printed type and bounds after the added labels. The finished figures must remain static and self-contained.

### 4.4 Station word ceiling and station map

`station_words.py` reports `s28-4` 1,111 words, `s28-5` 913 and `s28-6` 948. The built-surface census uses a different count method and reports 1,076, 971 and 1,012. Both tools agree that all three exceed 650. The Implementor's own return says 119 stations across the book exceed the ceiling, and that planned station splits change plate-slot positions and require the planner to redraw the station set and plate promises. Do not split or renumber these stations ad hoc. Obtain an approved station map and plate-slot plan, then split without deleting facts or breaking the twelve-answer table and transcripts.

For context, `station_words.py` also reports `s9-11` 891, `s9-12` 935, and Chapter 13 `s12-1` 853, `s12-9` 677, `s12-10` 682 and `s12-13` 1,046. Earlier accepted story scopes remain intact. The `s12-1` acceptance is not reopened here. Ask the Chief Architect how the 650-word rule is to be reconciled with the existing accepted scope before changing any previously accepted station map.

## 5. Other source and acceptance limits

- Chapter 09's accessible figures pass the specified format repair, but the exact case name and holding for the 2024 ladder and the route claims involving Articles 3, 4 and 368 were not independently checked against opened primary legal texts in this audit. The Implementor return identifies the missing operative Constitution text and judgment text as source blockers.
- The Chapter 13 N03 scope note records an opened Representation of the People Act 1950 First Schedule for the Lok Sabha allocation, but says Article 330, the Fourth Schedule and the full Delimitation Order, 2008 were not opened. The accepted scope does not certify those source claims. The fixed counts supplied by the Chief and user remain binding.
- No external legal sources were opened for this audit. No Wikipedia, coaching handles or unverified URLs were used.
- The 31 publisher-owned license-blocked image rows are separate from station acceptance. They do not hold any of the accepted station-story scopes above. They remain Publisher-owned and open. This report makes no book-wide or publication certification.

## 6. Conclusion

The target passes its twelve automated gates, the print probe, dash scan, render-size check and strict figure check. The rendered illustrations are legible. The audit accepts only the explicit story scopes in Section 3. Page 29c still requires semantic lists, a worked M-08 calculation with primary sourcing, figure wrappers and accessible transcripts for all twelve sketches, at least six meaningful labels per sketch, and a planned station split. Chapter 09 still has unverified legal content and two stations above the word ceiling. No chapter signoff or whole-book certification is recorded.
