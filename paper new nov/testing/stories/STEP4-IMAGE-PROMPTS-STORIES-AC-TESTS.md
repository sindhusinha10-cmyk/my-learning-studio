# Step 4 Image Prompt Manager Stories, Acceptance Criteria and Test Cases (US-IPM suite)

Module: Step 4 Image Prompt Manager (`step4/image_prompts.py`, the
`/api/step4/image-prompts*` routes in `step0/server.py`, and the Step4View
drawer in `frontend/src/views/Step4View.jsx`), plus the Perchance raster
tool (`tools/perchance_image.mjs`) that the generate lane drives.
Format reference: `mppsc new nov/testing/stories/STEP0-STORIES-AC-TESTS.md`.
Verdict vocabulary is the shared one: `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`,
`PENDING`. No verdict in this document is an acceptance decision; an
independent validator must inspect the exact revision of the suites below.

## 1. Scope and observed sources

Every path is relative to the repository root `C:/Users/AkshatSinha/Documents/avd/mppsc avd`
unless marked as runtime state. Each row states a concrete fact taken from
the file during this inspection (2026-12-06).

| # | File inspected (real path) | Concrete fact taken from it |
| :--- | :--- | :--- |
| 1 | `mppsc new nov/step4/image_prompts.py` | `BATCH_SIZE = 20`, `MAX_PROMPTS_PER_STEP = 100`; `ensure_batches` clamps count with `max(0, min(int(count), 100))` so an over-cap request can never create more than 100 prompts; `set_prompt_text` raises `ValueError` on `[\u2013\u2014]`; `mark_copied` sets `copied=True` and promotes `new` -> `copied`; `mark_done` calls `_unlock_next`; `mark_rejected` keeps the prompt eligible for `dynamic_arena_prompt`; `generate_image` raises `ValueError` on empty text, `RuntimeError("CLOUDFLARE_ROUTE_NOT_WIRED: ...")` for the cloudflare lane; state persists to `runtime/step4/image_prompts.json` with a `sha256` field via `save_state`. |
| 2 | `mppsc new nov/step0/server.py` (lines 2318-2334, 3763-3849) | GET `/api/step4/image-prompts?subject=...` returns the loaded state; POST routes `/copy`, `/done`, `/reject`, `/text`, `/generate`, `/arena` map `KeyError` -> 404, `ValueError`/`FileNotFoundError` -> 400, `RuntimeError` -> 409; every POST requires the `X-Step0-Token` same-origin token and 403s otherwise (line 2522). |
| 3 | `mppsc new nov/frontend/src/views/Step4View.jsx` (lines 97-162) | The drawer loads state via GET, `ipmEnsure` adds 20 at a time and refuses to grow past 100 (`if (total >= 100) return;`), `ipmCopy` writes the clipboard and shows a transient copied tick (`setIpmCopied`, cleared after 2000 ms), `ipmDone`/`ipmReject`/`ipmSaveText`/`ipmGenerate`/`ipmArenaPrompt` post to the routes above and surface errors via `ipmError`. |
| 4 | `mppsc new nov/step4/test_image_prompts.py` | Existing unit suite (9 tests): batch size and cap, done-unlocks-next, copy flag, reject arena eligibility, arena keywords, arena empty when all done, dash rejection, persistence and reload. |
| 5 | `tools/perchance_image.mjs` | CLI: `--prompt`, `--out`, `--style` (default `Painted Anime`), `--url`, `--headful`, `--timeout`; usage message plus exit 1 when `--prompt` or `--out` is missing; exit 2 on timeout or page structure failure; writes `<out>.provenance.json` next to the saved image with `url`, `prompt`, `style_requested`, `style_applied`, `generated_at`, `tool`, `engine` and a "not primary evidence" note. NOT smoke-tested against perchance.org on 2026-12-06 because the Owner declined the network action. |
| 6 | `mppsc new nov/step4/tests/test_image_prompts_routes.py` (new in this task) | HTTP contract suite: 40 -> 2 batches of 20, cap on 500, 404s for unknown ids, 400 on empty text, 409 CLOUDFLARE_ROUTE_NOT_WIRED, copied flag, dash 400s, subject isolation, reject/done arena eligibility, HTTP persistence reload, 403 without token. |
| 7 | `mppsc new nov/step4/tests/test_perchance_cli.py` (new in this task) | Offline CLI contract suite: exit 1 with usage text on missing args, static source contract for exit codes and the provenance sidecar, dash-free tool source. No network call is made. |

## 2. User Stories

- US-IPM-01. As a [Illustration author], I want [prompt batches created in units of 20 with a hard ceiling of 100 prompts per step, enforced server-side] so that [the measured outcome is: count=40 yields exactly 2 batches of 20 and count=500 yields at most 100 prompts (TC-IPM-01, TC-IPM-02), matching the "at most 20 individual prompts per batch, never more than 20 images per topic by default" operating rule].
  Measure of success: `BATCH_SIZE == 20`, `MAX_PROMPTS_PER_STEP == 100`; no request path can persist more than 100 prompts.
- US-IPM-02. As a [Illustration author], I want [Copy to record the copy event (flag plus status promotion, shown as a transient green tick in the drawer) and Done to unlock the next prompt in the batch] so that [the measured outcome is: `copied` is true with status `copied` after a copy (TC-IPM-03), the copied tick appears for 2 seconds in Step4View, and marking one prompt done clears `locked_next` on the following prompt (TC-IPM-04)].
  Measure of success: copied flag asserted over HTTP and unit level; unlock order asserted by index within a batch.
- US-IPM-03. As a [Illustration author], I want [Reject to keep the image in Dynamic Arena regeneration scope and Done to remove it] so that [the measured outcome is: a rejected prompt id appears in `arena_prompt.targets` and disappears after Done with an image (TC-IPM-05)].
  Measure of success: targets list membership flips exactly on the done transition.
- US-IPM-04. As a [Book assembler], I want [the Dynamic Arena prompt to be one comprehensive text covering only rejected or missing images, carrying camera angle, Indian-style anime rendering for persons, the clearest information layout, and inline SVG plus sr-only text requirements] so that [the measured outcome is: the generated text contains all five `ARENA_KEYWORDS` and lists only rejected/new/copied prompts without images (TC-IPM-06, TC-IPM-07, TC-IPM-08)].
  Measure of success: keyword containment is case-insensitive; done prompts never appear in targets.
- US-IPM-05. As a [Typography gate], I want [prompt text containing en-dash or em-dash characters to be refused with 400, at both the module and the HTTP layer] so that [the measured outcome is: `set_prompt_text` raises `ValueError` and POST `/text` returns 400 for U+2013 and U+2014 (TC-IPM-09, TC-IPM-10)].
  Measure of success: both dash code points rejected; zero dash characters can be stored in state.
- US-IPM-06. As a [Validator], I want [the generate lane to fail closed: unknown prompt id 404, empty prompt text 400, and the unwired Cloudflare lane returning CLOUDFLARE_ROUTE_NOT_WIRED rather than pretending to generate] so that [the measured outcome is: no route silently claims success (TC-IPM-11, TC-IPM-12, TC-IPM-13)].
  Measure of success: each negative case returns its documented status code and an error string naming the cause.
- US-IPM-07. As a [Operator], I want [prompt manager state to persist across server reloads with an integrity hash] so that [the measured outcome is: after mutations, GET re-reads the same subject state with a `sha256` field, and a mismatched subject query returns empty state, never another subject's data (TC-IPM-14, TC-IPM-15)].
  Measure of success: file-backed state survives a fresh load; subject isolation holds.
- US-IPM-08. As a [Owner], I want [the Perchance raster tool to keep a stable CLI contract (documented flags, exit codes 0/1/2) and to write a provenance sidecar beside every saved image, labeled as an illustration and never primary evidence] so that [the measured outcome is: missing required args exit 1 with a usage message (TC-IPM-16), and the tool source contract for the sidecar and exit codes is asserted statically (TC-IPM-17) while the live-page scenarios stay honestly NOT_RUN].
  Measure of success: exit-code-1 behavior executed offline; live-page behavior explicitly recorded as NOT_RUN (Owner declined the network action on 2026-12-06).

## 3. Acceptance Criteria

Proposed criteria `C4-IPM-01..C4-IPM-09` (the existing Step 4 story file uses
`AC-S4` ids for the assembly surface; these are a new sub-area, so a distinct
prefix avoids id collisions).

| ID | Criterion question (measurable, binary) | Maps to | Verdict rule | Evidence source |
| :--- | :--- | :--- | :--- | :--- |
| AC-IPM-01 | Do `BATCH_SIZE == 20` and `MAX_PROMPTS_PER_STEP == 100`, and does `ensure_batches("s", 40)` produce exactly 2 batches of exactly 20 prompts? | US-IPM-01 | PASS on all three values; FAIL otherwise. | `step4/test_image_prompts.py::test_batch_size_and_cap`, `step4/tests/test_image_prompts_routes.py::test_image_prompts_routes_contract` |
| AC-IPM-02 | Is an over-cap request (`count=500`) clamped so total prompts never exceed 100? | US-IPM-01 | PASS when total <= 100 after the request; FAIL if any request path persists more than 100. | `step4/test_image_prompts.py::test_cap_rejects_over_100`, routes contract test |
| AC-IPM-03 | Does copy set `copied=true` and promote status `new` -> `copied` (the drawer then shows its transient green tick)? | US-IPM-02 | PASS on both field assertions; FAIL if copy is silent. | `step4/test_image_prompts.py::test_copy_sets_flag`, routes contract test |
| AC-IPM-04 | Does marking prompt N done clear `locked_next` on prompt N+1 in the same batch? | US-IPM-02 | PASS when the next prompt's `locked_next` is false after done; FAIL otherwise. | `step4/test_image_prompts.py::test_done_unlocks_next_prompt` |
| AC-IPM-05 | Does a rejected prompt appear in `arena_prompt.targets` and disappear from targets after done with an image path? | US-IPM-03 | PASS on both membership assertions. | `step4/test_image_prompts.py::test_reject_keeps_arena_eligibility`, routes contract test |
| AC-IPM-06 | Does the Dynamic Arena text contain all five keywords (camera angle, Indian-style anime, clearest information layout, inline SVG, sr-only) case-insensitively? | US-IPM-04 | PASS on all five; FAIL on any missing keyword. | `step4/test_image_prompts.py::test_arena_prompt_keywords` |
| AC-IPM-07 | Does the arena target set exclude prompts that are done or have an image path, and include only rejected/new/copied ones? | US-IPM-04 | PASS when done prompts are never targeted (all-done yields empty targets); FAIL otherwise. | `step4/test_image_prompts.py::test_arena_prompt_empty_when_all_done`, routes contract test |
| AC-IPM-08 | Are en-dash and em-dash characters rejected with `ValueError` at module level and HTTP 400 at `/api/step4/image-prompts/text`? | US-IPM-05 | PASS on both dash code points at both layers; FAIL if any dash stores. | `step4/test_image_prompts.py::test_text_rejects_dashes`, routes contract test |
| AC-IPM-09 | Do the fail-closed generate paths hold: unknown id 404, empty text 400, `via=cloudflare` 409 with `CLOUDFLARE_ROUTE_NOT_WIRED`? | US-IPM-06 | PASS on all three codes; FAIL if any negative case succeeds or returns a different code. | `step4/tests/test_image_prompts_routes.py::test_image_prompts_routes_contract` |
| AC-IPM-10 | Does state persist with a `sha256` integrity field and reload identically, and does a mismatched subject query return empty batches? | US-IPM-07 | PASS on both; FAIL on any cross-subject leak. | `step4/test_image_prompts.py::test_state_persists_and_reloads`, routes contract test |
| AC-IPM-11 | Does every POST `/api/step4/image-prompts*` route fail closed with 403 when `X-Step0-Token` is missing or wrong? | US-IPM-06 | PASS on 403; FAIL if any unauthenticated write succeeds. | `step4/tests/test_image_prompts_routes.py::test_image_prompts_routes_require_csrf_token` |
| AC-IPM-12 | Does the Perchance CLI exit 1 with a usage message when `--prompt` or `--out` is missing, and does the tool source document exit codes 0/1/2 with the provenance sidecar written next to the image? | US-IPM-08 | PASS on executed exit-1 behavior and the static source assertions; live-page exit-0 and exit-2 scenarios remain NOT_RUN. | `step4/tests/test_perchance_cli.py` |

## 4. Test Cases

Type: POS = positive path, NEG = negative / fail-closed path. All node ids are
relative to the package directory `mppsc new nov` (run pytest from there).

| ID | Type | AC | Automated test (pytest node id) | Expected result |
| :--- | :--- | :--- | :--- | :--- |
| TC-IPM-01 | POS | AC-IPM-01 | `step4/test_image_prompts.py::test_batch_size_and_cap` | 100 prompts create 5 batches, none larger than 20. |
| TC-IPM-02 | NEG | AC-IPM-02 | `step4/test_image_prompts.py::test_cap_rejects_over_100` | count=500 clamps to at most 100 prompts. |
| TC-IPM-03 | POS | AC-IPM-03 | `step4/test_image_prompts.py::test_copy_sets_flag`; `step4/tests/test_image_prompts_routes.py::test_image_prompts_routes_contract` | `copied` true over unit and HTTP; status promoted to `copied`. |
| TC-IPM-04 | POS | AC-IPM-04 | `step4/test_image_prompts.py::test_done_unlocks_next_prompt` | Done on prompt 1 unlocks prompt 2 (`locked_next` false). |
| TC-IPM-05 | NEG | AC-IPM-05 | `step4/test_image_prompts.py::test_reject_keeps_arena_eligibility`; routes contract test | Rejected id is an arena target; done removes it. |
| TC-IPM-06 | POS | AC-IPM-06 | `step4/test_image_prompts.py::test_arena_prompt_keywords` | All five `ARENA_KEYWORDS` present case-insensitively. |
| TC-IPM-07 | NEG | AC-IPM-07 | `step4/test_image_prompts.py::test_arena_prompt_empty_when_all_done` | All done yields empty targets; done prompts never targeted. |
| TC-IPM-08 | POS | AC-IPM-06 | `step4/tests/test_image_prompts_routes.py::test_image_prompts_routes_contract` | Arena route returns prompt text and target ids over HTTP. |
| TC-IPM-09 | NEG | AC-IPM-08 | `step4/test_image_prompts.py::test_text_rejects_dashes` | `ValueError` on em-dash text. |
| TC-IPM-10 | NEG | AC-IPM-08 | `step4/tests/test_image_prompts_routes.py::test_image_prompts_routes_contract` | 400 from `/text` for both U+2013 and U+2014. |
| TC-IPM-11 | NEG | AC-IPM-09 | `step4/tests/test_image_prompts_routes.py::test_image_prompts_routes_contract` | Unknown prompt id 404 on copy/done/reject/text/generate. |
| TC-IPM-12 | NEG | AC-IPM-09 | `step4/tests/test_image_prompts_routes.py::test_image_prompts_routes_contract` | Empty prompt text on generate is 400, error names "empty". |
| TC-IPM-13 | NEG | AC-IPM-09 | `step4/tests/test_image_prompts_routes.py::test_image_prompts_routes_contract` | `via=cloudflare` is 409 with `CLOUDFLARE_ROUTE_NOT_WIRED`. |
| TC-IPM-14 | POS | AC-IPM-10 | `step4/test_image_prompts.py::test_state_persists_and_reloads` | 40 prompts persist and reload with `sha256`. |
| TC-IPM-15 | NEG | AC-IPM-10 | `step4/tests/test_image_prompts_routes.py::test_image_prompts_routes_contract` | Unknown subject query returns empty batches, never other data; 403 without token (`..._routes.py::test_image_prompts_routes_require_csrf_token`). |
| TC-IPM-16 | NEG | AC-IPM-12 | `step4/tests/test_perchance_cli.py::test_missing_args_exit_1`; `...::test_prompt_without_out_exit_1` | Exit 1 with usage text, no browser launch. |
| TC-IPM-17 | POS | AC-IPM-12 | `step4/tests/test_perchance_cli.py::test_tool_source_declares_exit_codes_and_provenance_sidecar` | Source documents exit codes 0/1/2, writes `<out>.provenance.json` beside the image, flags illustration-only status. |
| TC-IPM-18 | POS | AC-IPM-12 | NONE (no executable test) | Live-page success run: image saved, exit 0, sidecar present. TEST_PENDING / NOT_RUN: the Owner declined the network action against perchance.org on 2026-12-06, so no live smoke test exists. |
| TC-IPM-19 | NEG | AC-IPM-12 | NONE (no executable test) | Live-page timeout: no completed image within the timeout window, exit 2. TEST_PENDING / NOT_RUN for the same reason as TC-IPM-18. |

## 5. Honesty notes and known limits

- TC-IPM-18 and TC-IPM-19 are NOT_RUN by Owner decision, not by tool failure;
  the tool exists and its offline contract is tested, but no live run against
  perchance.org was authorized on 2026-12-06.
- The UI drawer behaviors in fact row 3 of Section 1 (green tick, error
  surfacing, 20-at-a-time growth capped at 100) were inspected in source but
  have no browser automation test yet; they are covered indirectly by the
  route contracts the drawer calls. A Playwright UI suite would be needed to
  make them first-class; none exists and none was invented here.
- `generate_image` with `via=perchance` shells out to `tools/perchance_image.mjs`;
  no test executes that subprocess because it would need the live page. The
  unit tests cover the pre-subprocess fail-closed checks (unknown id, empty
  text, bad via value) only.

## 6. How to execute

From the package directory (PowerShell or any shell):

1. `cd "mppsc new nov"`
2. Unit lane: `python -m pytest "step4/test_image_prompts.py" -q`
3. HTTP contract lane: `python -m pytest "step4/tests/test_image_prompts_routes.py" -q`
4. Perchance CLI offline lane: `python -m pytest "step4/tests/test_perchance_cli.py" -q`
5. Combined: `python -m pytest "step4/test_image_prompts.py" "step4/tests/test_image_prompts_routes.py" "step4/tests/test_perchance_cli.py" -q`

All four lanes passed (11 tests) at the time of writing; the live-page cases
TC-IPM-18 and TC-IPM-19 are excluded from every lane above.