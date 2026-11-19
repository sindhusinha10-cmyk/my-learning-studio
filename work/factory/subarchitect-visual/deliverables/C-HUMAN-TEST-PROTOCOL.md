# Deliverable C: Human Operator Test Protocol (Screen Reader, Keyboard, Greyscale, A4, Offline, Responsive)

Status: `PROPOSED`, `NOT_RUN`.
This protocol is a procedure for a human tester. The lane does not execute it, cannot execute it, and must never report any line of it as `PASS` until a named human records a run against a named artifact hash.
Applies to: any static topic page in the book, including the frozen `history-1858` r4 pair and any future r5.
Operator: a person who did not author or build the page under test.
Expected time: 90 to 120 minutes for one page.
Companion machine-readable form: `04-TEST-MATRIX.md` (tests T-AC1 to T-AC8).

## 0. Rules that apply to the whole protocol

1. Record the artifact under test by path, byte count, and SHA-256 before any test. Any later edit invalidates the run.
2. Record tool, version, and platform for every check.
3. Record the result as one of: `PASS_EXECUTED`, `FAIL`, `PARTIAL`, `NOT_RUN`, `BLOCKED_NO_TOOL`. `PASS_EXECUTED` means only that the stated steps were completed and the stated criterion met. It never means the page is approved.
4. Quote the exact observed string, number, or behaviour. "Looks fine" is not a result.
5. Do not fix anything during a run. Report defects; the builder repairs; a new run happens at the new hash.
6. Zero em dashes and zero en dashes are a requirement. If the operator's own notes introduce one, fix the note before submitting.
7. Never substitute a DOM inspection, a validator output, or an automated contrast score for a human assistive-technology run. Those are helpers, not the run.
8. Do not commit or push. Return the filled record to the lane.

## 1. Setup

| Item | Requirement | Record |
|---|---|---|
| Page under test | local file, opened with `file://`, no server | path, bytes, SHA-256 |
| Browser | Chrome, Edge, Firefox, or Safari, at current stable | name and version |
| Screen reader | NVDA (Windows, with Firefox or Chrome) or VoiceOver (macOS or iOS Safari) | name, version, browser pairing |
| Print target | physical A4 printer, or PDF print-to-file at 100 percent scale, plus a greyscale render | driver and output path |
| Zoom states | 100 percent, 200 percent, browser text-only zoom if available | as used |
| Viewports | 360, 768, 1024, 1440 CSS px width | device or emulation |
| Network | an isolatable network (airplane mode, adapter off, or a blocking rule) | method used |

Precondition check: confirm the artifact hash matches the hash in the review record you were sent. If it does not match, stop and report `BLOCKED_STALE_TARGET`.

---

## 2. Test 1: Screen reader

### Part A: NVDA walkthrough

1. Open the page, press `Insert + Home` to start at the top.
2. Walk the whole page with `Down arrow` only. Do not use headings or landmarks to skip.
3. Record what is spoken for: document title, first landmark, the `standfirst`, each `h2`, each paragraph, each list, each table caption, each table header row, the figure region, the SVG, the text twin, the figcaption, the sources table, the footer.
4. At the figure, record exactly what is announced when the SVG is reached: is it announced as an image, is its name spoken, is the description spoken, is anything read twice?
5. Press `NVDA + B` for the landmark list, then `H` for the heading list. Copy both lists into the record.
6. Read every table with table navigation (`T` then `Alt + Down` / `Alt + Right`) and record how each data cell is announced, including whether column headers are repeated.
7. Record every string spoken that contains a dash character.

| Field | Value |
|---|---|
| NVDA version and browser | |
| Is the figure announced as one image with a name? | |
| Exact announced name | |
| Exact announced description, first 40 words | |
| Is any content spoken twice (SVG description plus twin)? | |
| Landmark list observed | |
| Heading list observed, with level errors | |
| Tables navigable, headers repeated? | |
| Unnamed or generic regions encountered | |
| Reading-order breaks | |
| Result | `NOT_RUN` until filled |

### Part B: VoiceOver walkthrough (second pass, different engine)

1. Enable VoiceOver, open in Safari, start from the top, swipe right through the page.
2. Repeat steps 3 to 7 of Part A.
3. Report any content reachable in NVDA but not in VoiceOver, or announced with different wording. Two engines are required because a single engine hides its own quirks.

### Part C: Acceptance criteria

1. Every factual paragraph is spoken with no reliance on visual-only markers.
2. The figure is announced as an image with a name that states the relationship, not "graphic" or a file name.
3. Where the description and the twin both speak, decide which one is authoritative and record the duplication as a finding, not as a pass.
4. No heading level is skipped. No region is unnamed.
5. Every table row and column header is announced with its cells.
6. Nothing essential is conveyed only by "see figure above" wording.

### Part D: Known issues the operator must specifically confirm or deny on the r4 pair

1. No `main` landmark exists, so the page may announce no primary region.
2. The footer sits inside `article`, so no `contentinfo` landmark is produced.
3. Ten named `region` landmarks exist; confirm each is useful, not noise.
4. The text twin may be announced in addition to the SVG description. Record the full spoken text of both.

## 3. Test 2: Keyboard

The book surface has no interactive controls, so this test confirms an absence rather than exercising a widget. Do not mark it "not applicable" without running it.

1. Close the mouse. Press `Tab` from the address bar until focus wraps.
2. Record every stop: element, visible focus indicator present, order, and whether any stop is a skip target that cannot be reached.
3. Press `Down`, `Up`, `Home`, `End`, `PageUp`, `PageDown`, and Space and confirm nothing traps focus and nothing scrolls the page out of a readable state.
4. Zoom to 200 percent and repeat step 1. Confirm all content reachable without horizontal scrolling.
5. Confirm there is no element whose only purpose is visual, such as a hover tooltip or a click-to-reveal note. If one exists, that is a finding against the static invariant.
6. Confirm each table is fully readable without a pointer, using arrow keys in the screen reader's table mode.

| Field | Value |
|---|---|
| Tab stops observed (count and list) | |
| Focus visible on every stop? | |
| Focus trap found? | |
| Content reachable at 200 percent? | |
| Hover or click-only content found? | |
| Result | `NOT_RUN` until filled |

## 4. Test 3: Greyscale

1. Convert the printed page or the page image to 8-bit greyscale. Record the method (printer greyscale driver, or `ImageMagick` `-colorspace Gray`).
2. Print at A4, 100 percent scale, no colour.
3. Read the figure with a printed copy under normal room light, then photograph it at phone-camera distance and check the photograph too. A distinction that survives the printer but dies in a phone photo fails, because learners share photos of pages.
4. For each marker, confirm it is separable from every other marker without colour: triangle, two bars, hatch fill, dashed border, solid white box, light panel, and any boundary panel present.
5. Record the contrast measured by eye between the light panel and the white box. If a reader cannot tell them apart, confirm whether the text inside the panel still carries the meaning.
6. Record every distinction that relies on tone alone.
7. Check microtext sizes at 9.5, 10.5, and 11 pixels as printed, and state which are readable and which are not.

| Field | Value |
|---|---|
| Method used | |
| Separable in greyscale: triangle / bars / hatch / dashed / white / light panel | |
| Distinctions relying on tone alone | |
| Smallest readable print text | |
| Photograph check | |
| Result | `NOT_RUN` until filled |

## 5. Test 4: A4 print

1. Print to PDF at A4 portrait, default margins, 100 percent scale, background graphics on, and record browser plus version.
2. Record total page count.
3. For each figure, record which page it starts and ends on, and whether it is split across a page break.
4. Confirm no orphaned heading at a page bottom and no caption separated from its figure.
5. Confirm every table header row is understandable on any page where the table continues.
6. Check the text-twin visibility rule: with the default print stylesheet the twin is screen-reader-only and must not appear in print. Confirm it is absent in the PDF. Then print once with the text-only print option enabled and confirm the twin appears and the figure does not become meaningless.
7. Confirm no content is clipped, that no column of a matrix falls outside the print area, and that horizontal content does not get cut at the right margin.
8. Confirm the dash invariant on paper as well as on screen.

| Field | Value |
|---|---|
| PDF path and hash | |
| Page count | |
| Figure placement, split yes or no | |
| Orphan or widow headings found | |
| Table continuation readable | |
| Twin absent in default print, present in text-only print | |
| Clipped content | |
| Result | `NOT_RUN` until filled |

## 6. Test 5: Offline

1. Open DevTools, set networking to offline, and reload with the cache disabled.
2. Confirm the page renders fully, every figure draws, and no request is pending.
3. Save the page as single-file HTML on a machine with no network, open it from a USB copy, and confirm identical rendering to the online case.
4. Confirm zero external requests of any kind: fonts, scripts, images, analytics, icons. Record the request list.
5. Confirm zero client JavaScript is required: with scripting disabled, reload and confirm every teaching element is present, including all figures and twins.

| Field | Value |
|---|---|
| Requests observed while online (count and list) | |
| Requests observed in offline mode | |
| Identical render offline? | |
| Render with JavaScript disabled complete? | |
| Result | `NOT_RUN` until filled |

## 7. Test 6: Responsive

1. At 360, 768, 1024, and 1440 CSS px, record: any horizontal page scrollbar on `body`, any clipped text, any overlapping label, any table requiring horizontal scroll, and whether the SVG scales with its container while keeping its aspect ratio.
2. Zoom the browser to 200 and 400 percent at 360 and 1024 px and repeat the observations.
3. Confirm text never overlaps inside the SVG. SVG text does not reflow, so scaling is where a figure usually breaks; read every label at 360 px width and list any unreadable one.
4. Confirm that no information appears at one viewport and disappears at another.
5. If the page ships a wide-figure scroll wrapper, confirm scrolling it does not hide anything without a visible cue, and that the twin is always available as the alternative.

| Field | 360 | 768 | 1024 | 1440 |
|---|---|---|---|---|
| Horizontal scrollbar | | | | |
| Clipped or overlapping text | | | | |
| Table needs horizontal scroll | | | | |
| SVG aspect preserved | | | | |
| SVG labels readable | | | | |
| Result | `NOT_RUN` until filled | | | |

## 8. Reporting

Return one record with:

1. Artifact path, byte count, SHA-256.
2. Tool versions.
3. Every table above filled, with `NOT_RUN` where a part could not be executed and the reason.
4. A defect list, each item with a reproduction step, expected, observed, and the exact string or measurement.
5. The verbatim spoken transcript of the figure region from Test 1.
6. A statement of what was not tested, written as `NOT_RUN`, never as an assumption.
7. Zero em dashes and zero en dashes in the record itself.

## 9. What this protocol never produces

1. No release approval, no gate closure, and no chapter acceptance.
2. No claim that a page is accessible because a validator returned no errors.
3. No screen-reader result inferred from markup.
4. No learner evidence. Learner probes are covered by a separate instrument and a separate non-author administration record.
