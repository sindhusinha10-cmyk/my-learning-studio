# Deliverable D: Image Prompt Policy

Status: `PROPOSED` as factory policy; operative as lane policy from 2026-11-18.
Lane: Sub-Architect for Visual and Teaching Systems.
Sources checked: `KNOWLEDGE-TRANSFER-MASTER-2026-11-18.md` sections 2, 9, 14, 16, 22; `AGENTS.md` sections 0, 1, 4; `work/factory/VISUAL-AND-TEACHING-POD-PLAN-2026-11-18.md`; `work/factory/OPENROUTER-FREE-MODEL-REGISTER.md`; `work/factory/OPENCODE-FREE-MODEL-REGISTER.md`; `work/factory/FREE-MODEL-ADMISSION-MATRIX.md`; `work/topics/history-1858/charter.yaml` (`scene_decision`, `sample_image_note`); `work/factory/FROZEN-ARTIFACT-REGISTER.md`.
Scope note: this policy does not require an owner decision to bind this lane. Only a factory-wide exception would change it, and this lane cannot grant one.

## 1. Policy statement in one line

**This lane generates no images, writes no image prompts for execution, and treats every raster image as non-evidence that can never satisfy a visual gate.**

## 2. Confirmed facts of record

| ID | Confirmation | Evidence |
|---|---|---|
| D-1 | A generated image cannot satisfy the seven-row gate. Gate `G1-1858-A3` requires a static seven-row matrix as SVG with a valid `viewBox`, unique `title` and `desc` IDs, direct labels, and an adjacent equivalent text twin, plus greyscale and print checks and named qualifiers. A raster has no `viewBox`, no element IDs, no selectable text, no claim IDs, no text twin, and no deterministic reading order. It fails the contract structurally, before any question of truth. | charter `visual_obligations` and gate A3; pod plan Stage 4 and Stage 7 |
| D-2 | Omni is not an image generator. It is a multimodal input model: it can take media in and return text. It has no image output capability and was never an image fallback. | master sections 14 and 16 item 17; OpenRouter register section "Image generation finding" |
| D-3 | Gemini image quota was observed at `0/0`. It must not be retried. Zero allowance is a stop condition under the free-model rule, and a catalog entry is not a quota test. | master section 14; OpenRouter register; master blocker 14 |
| D-4 | The only free image candidate observed anywhere in the registers is Recraft V4.1 Flash V2 (free), listed as `OBSERVED, NOT ADMITTED`, expiring 2026-11-28, with an unconfirmed exact model ID, and described as text-to-image only with no image input, style, or style-reference support. It is unapproved until tested. | OpenCode register lines 15 and 77; OpenRouter register lines 23 and 122 |
| D-5 | The local file `image repo/p06-1858-proclamation.jpg` is an illustrative painting, not a documentary record. It is not evidence and cannot authenticate the ceremony. | charter `sample_image_note` |
| D-6 | No documentary scene is approved for 1858. A generated Allahabad scene would be atmosphere only, must contain no typography, must carry an illustrative-reconstruction badge, and cannot authenticate the ceremony. If no documented setting exists, the scene is omitted. | charter `scene_decision` |
| D-7 | The book surface is static HTML plus print CSS. No engine work, no animation, no video, no interactive visual component. Every teaching visual must be a static table, list, timeline, flowchart, mind map, graph, SVG figure, or print-safe illustration, and every page must remain complete with JavaScript disabled. | `AGENTS.md` section 0 |
| D-8 | Generated imagery presented as historical evidence is on the never-again list. | master section 22 item 1 |

## 3. Classification of every image class

| Class | Definition | Allowed in learner pages? | Carries claims? | Satisfies a visual gate? |
|---|---|---|---|---|
| A. Static SVG figure | Deterministic vector with IDs, text, and a twin | Yes, primary path | Yes, with claim IDs | Yes, the only path |
| B. Static HTML table, list, timeline, stepper | Text-first structure | Yes | Yes | Yes, where the charter form allows |
| C. Scanned artefact from an opened source with provenance, locator, and rights decision | Documentary reproduction | Only after A1 and rights close | As source display, never as the sole carrier of a claim | Only as an addition to an SVG or table, never instead of one |
| D. Hand-drawn exam-style sketch drawn by a named human, reviewed like a figure | Instructional sketch | Only with an approved plan, a twin, and a review | Yes | Yes, same contract as SVG |
| E. Generated raster illustration | Output of any text-to-image model | **Prohibited as evidence. PROPOSED: prohibited entirely in this factory at present** | **No. Never** | **No** |
| F. Stock or third-party historical artwork | Externally sourced raster | Requires rights decision plus provenance | No without source work | No |

Rule for classes E and F: they may never carry a fact, a date, a name, a boundary, a map, a diagram, or an institutional relationship. If a learner can learn a fact from the image, the image is out of policy and the fact must move to class A or B.

## 4. Prompt policy

1. **No prompt is written for execution in this lane.** No image-generation prompt enters any artifact, task packet, or dispatch under lane control. Any legacy prompt found in the repository is treated as a defect to be quarantined, not as a spec to fulfil.
2. If the owner ever authorises a non-evidence atmosphere asset, a prompt would be written only against a signed exception and would have to carry, at minimum: the explicit statement that the output is not evidence; zero text, zero lettering, zero captions, zero numerals, zero flags or insignia unless a dated canonical reference for that exact period is opened; no claim about who was present, what was worn, where a building stood, or what a room looked like; no depiction of a ceremony as an authenticated event; a required visible illustrative-reconstruction badge; a fixed licence record; and a hash-bound asset record naming the model, version, prompt, and date.
3. A prompt may not be used to produce anything a charter row, a claim, a map boundary, a troop figure, a council seat plan, or a document page has to represent. Representation of evidence is SVG or text, always.
4. Prompts must not name coaching channels, tutoring handles, or unverified compilations as visual references.
5. Model selection follows the free-model rules: no paid fallback, no automatic spillover, stop on zero allowance or unknown charge, and record the route in the task record. Catalog presence is never treated as entitlement.

## 5. Anti-patterns already visible in the legacy rules and how this lane handles them

| Legacy idea | Where it appears | Lane handling |
|---|---|---|
| "Master scene prompts are executed via Omni Flow" | `AGENTS.md` section 4, step 5 | Factually wrong about Omni (D-2). The lane does not execute scenes. Propose: rewrite that step to state that SVG and static tables are the visual path and that scene generation is suspended. |
| "Antigravity serves as fallback generator and image patcher" | `AGENTS.md` section 4 | No image model is approved, so there is nothing to fall back to. Antigravity remains decision-review only. |
| "High-fidelity historical scene cards with callouts" | `AGENTS.md` section 3 | Scene cards are permitted only as class D human-drawn or class A SVG callout figures, or as class C with provenance and rights. Not as generated rasters. |
| "Generated visual assets reside in `image repo/`" | `AGENTS.md` section 5 | Any asset there is class E or F and is non-evidence by default. It cannot satisfy gate A3. `image repo/p06-1858-proclamation.jpg` remains labelled as an illustrative painting per the charter. |
| "16:9 historical scene plate" | pod-plan role table | The lane treats a "scene plate" as needing a reader question and claim mapping, which a generated raster cannot provide. |

Proposed owner decision `OD-V6`: accept the rewrite of `AGENTS.md` section 4 step 5 and section 3 scene-card wording so the written rules stop describing an image pipeline the factory does not have. This lane will not edit `AGENTS.md`.

## 6. Testing requirement before any candidate could even be discussed

For a free image candidate such as the Recraft entry, the following must be executed and recorded by a non-author. All are `NOT_RUN` today.

| Test | Question | Status |
|---|---|---|
| T-IMG1 | Is the exact model ID confirmed in the live catalog today, not from a cached capture? | `NOT_RUN` |
| T-IMG2 | Is the listing still open, given the 2026-11-28 expiry? | `NOT_RUN` |
| T-IMG3 | Is the live entitlement nonzero and the cost zero for every component? | `NOT_RUN` |
| T-IMG4 | What is the output licence and redistribution right, and does it survive a book publication? | `NOT_RUN` |
| T-IMG5 | Does any output contain accidental text, numerals, insignia, or map-like lines? | `NOT_RUN` |
| T-IMG6 | Does any output imply period, dress, setting, or presence not asserted by a claim? | `NOT_RUN` |
| T-IMG7 | Does the candidate pass the visual gate contract at all (`viewBox`, IDs, twin, claim binding, greyscale, print)? | `FAIL_BY_TYPE`, structural, recorded as a policy finding rather than a test run |
| T-IMG8 | Can the asset print at A4 with no loss of legibility and no colour dependency? | `NOT_RUN` |

Even a full pass on T-IMG1 to T-IMG6 changes nothing about D-1: a raster still cannot carry the matrix. The most a pass could ever earn is permission to exist as clearly badged non-evidence atmosphere, which the current charter declines.

## 7. Standing decisions for this lane

1. The visual path for every chapter is static SVG plus an adjacent text twin, or a static HTML structure.
2. Gate A3 is met only by a contract-compliant figure. No image asset, prompt, plate, scene card, or collage counts.
3. The `0/0` Gemini route is closed. Do not retry it.
4. Omni is not an image generator; do not describe it as one in any record.
5. Recraft V4.1 Flash V2 (free) is unapproved, expiring, ID unconfirmed, and untested. It is not on any queue.
6. Any legacy prompt in the repository is quarantined and reported, not executed.
7. No file in this lane adds an image path, and no lead or specialist in this lane may propose one without naming `OD-V6` and the owner exception it needs.
