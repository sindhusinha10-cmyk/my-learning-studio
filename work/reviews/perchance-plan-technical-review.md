# Technical review: Perchance AI image lane plan

Reviewer: independent technical review session (no authoring, no project content edits).
Date basis: 2026-12-06/07 repo runtime. Scope: technical feasibility and completeness of the
Perchance automation plan only. Rights and provenance policy analysis is covered separately in
work/reviews/perchance-plan-rights-review.md and is cross-referenced, not duplicated.

## Verdict

REJECT as currently specified. The plan is a selector sketch, not a runnable lane. Separately,
the lane choice is not justified while Cloudflare Workers AI by API and the proven Duck.ai
pywin32 route exist. A re-proposal could reach APPROVE_WITH_CONDITIONS only after it passes the
falsification tests below and an explicit Owner rights decision exists (Owner decision remains
open in the mail record; no reviewer can supply it).

## Evidence inspected

1. `work/duck-ai-image/STEPS.md`. A proven end-to-end pywin32 lane: trigger (Tools menu,
   Create Image, clipboard paste, Enter), a measurable waiting condition (tab title becomes the
   prompt, stop button visible), a download route (right click, Save image as, native dialog
   control ids 1001 and 1), artifact naming and a real-format gotcha, and failure checks (PIL
   verify, coordinates re-measurement, DPI awareness). This is the completeness bar.
2. `tools/duck_ai_image.py` (187 lines). Same steps parameterized; includes negative-result
   handling: raises on missing window, missing Save dialog, missing file after save.
3. `AGENTS.md`. Section 1 (rights recorded before disclosure, generated imagery is illustration
   not evidence), 3.2 (provenance, factual fit, independent review per image), 4.2 (no
   self-acceptance), 7 (smallest adequate verified permitted free route), 8 (no unapproved
   persistence; foreground/event-driven Python only).
4. Mail: `work/coordination-v1/data/mail/chief/56d65257...json` and
   `.../deepai-legion/f7170e1c...json` (the plan itself: Playwright via
   `page.frame_locator('#outputIframeEl')`, set prompt, Art Style = Painted Anime, click
   Generate). Replies `antigravity-avd/e3f4ff46...json` and `a7f82af2...json` (no Playwright
   driver on the legion host; refusal to run before Owner rights decision; priority order
   Cloudflare API first, UI lane only if API route not admitted).
   Request `antigravity-avd/605eee9b...json` confirms no plan document, no Playwright attempt
   output, no screenshots, and no generated Perchance artifacts exist anywhere in the repo.
   `grep -ril perchance` over the whole repo hits only these mail files.
5. `work/step1-artifacts/avd/toc.json`. Counted only, for scope: a dict with 198 rows. Step 1
   itself is not reviewed here.
6. Live read-only DOM inspection (this review, no generation triggered) of
   https://perchance.org/ai-text-to-image-generator in an agent-owned Chromium tab via the
   DeepAI collaborative browser. Findings:
   - `#outputIframeEl` exists. Its src is `https://cd282495464c4f81bf84e2ef3974e6f6.perchance.org/ai-text-to-image-generator?__generatorLastEditTime=1774415135440`.
     That is a different origin (random generator-hash subdomain); direct outer-document access
     to the frame threw SecurityError. The subdomain hash and the lastEditTime query param are
     deployment-scoped, not stable identifiers.
   - Inside the frame: a prompt textbox, an Art Style combobox with roughly 87 options, and a
     `✨ generate` button are present, so the three planned actions are nominally real controls.
     `Painted Anime` is the pre-selected default, so the plan's "set Art Style = Painted Anime"
     is either a no-op or an accidental default dependence. Many other options are trademarked
     style brands (Disney, Pokemon, Ghibli, MTG), which is a content-risk surface, not a
     neutral style list.
   - The agent-driven tab logged repeated failures: `GET /api/alc` 403, `POST /api/ss` 403,
     `GET /api/securityData` net::ERR_FAILED (CORS block), plus a visible in-page indicator
     "This page has errors". The generation flow plausibly depends on these security endpoints.
   - Navigating to https://perchance.org/terms in the same automated context stalled on a
     Cloudflare "Performing security verification" challenge for over 12 seconds (Ray ID
     observed, turnstile stage element present). NOT_RUN: the full terms text was therefore not
     read; no claim here is made about specific ToS automation clauses.
   Honesty limit: the 403s and the Cloudflare stall are observed in this one agent-controlled
   Chromium environment only. They are evidence that the lane is fragile under automation on at
   least this host/context, not proof that every host or profile fails. No Duck.ai-style
   per-run measurement file for Perchance exists anywhere in the repo.

## Gaps (named against the five required functions)

1. Generation trigger: partially present (click Generate inside the frame) but the actual
   control locators, the cross-origin frame handling assumption, and any Terms/content-warning
   gate are untested. The plan never says which driver (Playwright Chromium vs pywin32) and the
   mail record shows the Playwright package is not installed on at least one candidate host.
2. Waiting condition: absent. Nothing defines how "image ready" is detected: no target DOM
   signal (new gallery image node, spinner removal, info icon appearing), no timeout budget, no
   queue/error-text detection ("This page has errors" was literally visible during a load that
   did nothing).
3. Download route: absent. The plan stops at "clicking Generate". Candidate byte routes and
   their falsifiability:
   - Right click plus "Save image as" native menu (Duck.ai-proven pattern; plausibly works
     over any rendered image in a real browser window; needs fresh coordinate measurement;
     incompatible with Playwright-managed pages that have no native menu automation).
   - Playwright download via a real download button: existence of such a button is unverified;
     trivially falsifiable by a frame-internal snapshot.
   - Read the in-frame `<img>` src and fetch it in frame context: works only if src is a blob
     URL minted inside that frame or a same-origin-with-frame https URL; fails if it is a
     data URL (then just decode) or a cross-origin URL the frame cannot fetch. Falsifiable by
     one evaluated `img.src` scheme check after any legitimate Owner-approved generation.
   - canvas.drawImage plus toDataURL: fails silently to a SecurityError if the image is
     cross-origin and not CORS-tagged; testable in-page without generation only after an image
     exists, so it is not pre-provable.
   - Network capture (`page.on('response')`): plausible and the strongest candidate, since the
     plugin fetches the raster from a Perchance API endpoint; but CORS-blocked security
     endpoints suggest the response may be opaque, token-gated or WebSocket-routed. Falsifiable
     only against a live response log.
   No route is chosen, so none is engineered.
4. Artifact naming: absent. No slug convention, no extension policy (the Duck.ai lesson, saved
   JPEG forced under a .png path, is explicitly unhandled here), no output directory, no sidecar
   manifest binding file to prompt.
5. Failure detection: absent. No handling for Cloudflare challenge pages, 403 security
   endpoints, generation-queue banners, quota/"too many requests" states, NSFW/content blocks,
   blank or placeholder images, or the wrong-format-on-disk case. Compare STEPS.md, which
   end-verifies every one of these for its own lane.

## Provenance completeness for book use

The plan captures prompt text and a style choice only. Missing: model identity (never disclosed
by the site; only "text-to-image-plugin" is visible), site version (the `__generatorLastEditTime`
param and subdomain hash change per deployment; must be recorded per run), UTC timestamp per
image, SHA-256 of bytes, real detected format via PIL, the URL/host actually served the bytes,
and saved rights/terms evidence with the date of inspection (currently NOT_RUN even for a human
browser; the automation lane could not even load the terms page). One genuine site feature the
plan missed: an info icon on each image reveals the exact used prompt; capturing that panel is a
real provenance source and should be mandatory in any re-proposal. Without the above, section 1
and 3.2 of AGENTS.md block any external disclosure use, as the companion rights review states.

## What would make a run unrepeatable or unsafe

- Cloudflare bot checks plus failing security endpoints (observed above): the same script may
  pass or fail by network, profile, IP reputation or day. Not a deterministic lane.
- Cross-origin frame on a random per-deployment subdomain: selectors, origin, and CSP change
  silently; no version pinning possible.
- Undisclosed and swappable upstream model: identical prompts are not reproducible over time;
  there is no model label to record.
- Unclear output licensing and unverified automation terms: for a book intended for external
  disclosure this is an open rights exposure, not a cosmetic gap.
- Generated-text artifacts, anime-default aesthetics, watermark or gallery/upload behavior
  (a "private gallery" and an upload-plugin exist; where user generations go is unknown and
  unverified). Issue: even retention/privacy of prompts is unrecorded.
- Shared free pool rate limits: batch runs invite 403/queue cascades and are rude to a service
  that prices no API plan.

## Lane comparison and answer to "is Perchance the right lane"

Reasoning, not preference:
1. Cloudflare Workers AI by API: scriptable headlessly today, returns bytes directly, names the
   model, runs under our own key and account terms, and rate limits are documented. Its one open
   question is Owner admission of cost/quota, which is a decision, not an engineering gap.
2. Duck.ai pywin32: proven end to end with an exact reproducible steps file and a parameterized
   script; trigger, wait, download, naming and verification all exist. Fragile to UI updates,
   but empirically working now on this host, one window at a time.
3. Perchance: zero completed runs, no plan document beyond the mail sketch, no driver installed
   where it was checked, cross-origin iframe, observed 403s on security endpoints, a Cloudflare
   challenge in the automation context, undisclosed model, and unclear output rights.
For a book lane needing per-image provenance and repeatability, Perchance is strictly dominated
by option 1 and, for a working raster fallback, by option 2. It adds no capability, only risk.
Therefore REJECT as a lane now; at most keep it as a documented last-resort fallback if both
other lanes are closed by Owner decisions.

## Falsification tests the plan must pass before any run

1. Frame reach test: on the intended driver, assert `#outputIframeEl` resolves and one
   in-frame locator (the generate button, name `✨ generate`) returns exactly one match. Fails
   cheaply if cross-origin handling is wrong. (Partially pre-run; a live DOM check like this
   review's is not a generation run.)
2. Trigger-observable test: prove the success signal exists before use: after submitting, a
   determinable state change (new image node, settled gallery slot, fetch response) must be
   nameable from console/network logs during a single authorized test image; "wait 40 seconds"
   alone is not a condition.
3. Byte-route test: for that one image, record the `img.src` scheme, the response headers of
   the URL that served it, whether in-frame fetch succeeds, and whether a download button
   exists. Exactly one route must be shown to yield verified bytes (PIL-openable, SHA-256,
   declared format) before batches are engineered.
4. Cloudflare/403 test: from the proposed production browser and profile, confirm
   `/api/alc`, `/api/ss`, `/api/securityData` do not 403 or CORS-fail, and that
   perchance.org/terms loads with challenge-free navigation; if the terms page cannot be read
   in the lane itself, the lane is unusable for rights capture as well as generation.
5. Provenance-capture test: the single authorized image must come with a sidecar record that
   already contains: full prompt, effective style selection and whether it defaulted, timestamp,
   full frame URL including lastEditTime, SHA-256, real format, note of whether an upstream
   model is named anywhere, and screenshot of the terms page as displayed at run time with the
   accepted-gate record (AGENTS section 1: possession is not permission).
6. Naming/extension regression: save one file to a `.png` target and prove the tool detects the
   real format and renames or converts instead of leaving a mislabeled file (Duck.ai precedent).
7. Idempotence/safety: rerun the same prompt twice and record whether bytes or model behavior
   differ; re-proposal must state the repeatability result honestly.

## Recommendation

Do not build or run a Perchance lane on the current plan. Keep inline SVG with sr-only twins as
the default visual lane; pursue Cloudflare Workers AI by API as the raster lane of record subject
to Owner admission; treat Duck.ai pywin32 as the proven manual fallback. If the Owner still wants
a Perchance fallback after the rights decision, require a plan document that passes tests 1-7 on
one authorized image, reuses the STEPS.md conventions (measured steps, gotchas, verification
command, negative-result handling), and logs the terms text and per-image sidecars as raw
evidence. A run that cannot pass test 4 as written has already failed.

## NOT_RUN and limits of this review

- No Perchance generation was triggered; this review did not click Generate or accept any gate.
- The full site terms were not read (Cloudflare challenge in the automated context); no specific
  ToS clause is quoted or claimed here.
- 403/CORS/Cloudflare observations come from one agent-controlled Chromium context on this host;
  another browser, profile or network may behave differently and some of them will also fail.
- The Duck.ai lane was reviewed as documentation and code only; it was not rerun in this session.
- Step 1 content was not reviewed; toc.json was counted only.
- Count notes: 198 rows in toc.json; 7 mail files in `antigravity-avd`, of which 3 mention
  Perchance (plus the two identical outgoing plan mails at chief/56d65257 and
  deepai-legion/f7170e1c); 14 more network entries
  in the page snapshot were truncated by the tool output cap and not individually assessed.

Independence note: a parallel rights review of the same plan exists
(work/reviews/perchance-plan-rights-review.md, verdict APPROVE_WITH_CONDITIONS, scoped to policy
rather than runtime feasibility). A peer notification in this session also referenced another
"perch-review-rights" delegated task; overlap was observed, none of its outputs were relied on,
and no project content other than this file was written.
