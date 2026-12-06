# DeepAI Comprehensive Execution Plan (Qwen lane) - Step by Step

Date: 2026-12-06. Branch: arena/deepai-master-factory (ONLY). Author lane: [qwen].
Companion to: work/coordination-v1/DEEPAI-MASTER-EXECUTION-PLAN.txt (1081-line master plan).

## 0. Hard constraints (non-negotiable, from AGENTS.md + Owner)

1. Work ONLY on branch arena/deepai-master-factory. Start every session with:
   `git pull --rebase --autostash origin arena/deepai-master-factory`.
   Never switch branches, never force push, never git init.
2. ZERO U+2013 and U+2014 characters in any authored file (code, Markdown, HTML,
   SVG, JSON, commit messages). Run `python tools/nodash.py "mppsc new nov"` before
   every commit. Also scan newly added files with the same check.
3. NEVER auto-accept Owner gates. Step 1 stays PENDING_M4_REVIEW until the Owner
   clicks "Accept TOC" in Factory Studio. Step 5 stays gated until the Owner clicks
   "Final Sign-Off". Any actor that flips these is rejected by design.
4. Never print, log, or commit raw API keys or PATs. secrets.enc unlocks only via
   Owner security answers. The GitHub PAT lives at
   C:\Users\AkshatSinha\Documents\avd\pat avd\github avd.txt (line 2); use it only
   as a push credential, never echo it.
5. No .vbs, wscript/cscript, Startup-folder launchers, or Task Scheduler persistence
   (AGENTS.md 8.4). No background daemons. All waiters run as bounded foreground scripts.
6. Commit prefix [qwen] for this lane. Report PREPARED / DISPATCHED / RUNNING /
   RESULT_READY / REVIEWED / ACCEPTED distinctly. Never invent peer dialogue, test
   results, or approvals.

## 1. Verified current state (evidence, checked 2026-12-06 ~21:35Z)

- Repo tip: 4720f198 (origin = local after pull --rebase). Ahead/behind: clean.
- Step 1 runtime skeleton (mppsc new nov/runtime/step1/skeleton.json):
  acceptance_status = PENDING_M4_REVIEW, 218 nodes
  (177 COVERED, 21 GAP, 20 LEGACY_REFERENCE). is_accepted_toc = false.
- Legion fix 1/2 pushed as ae0edbae (boilerplate filter + descriptive subtitles in
  step1/toc_extractor.py, tests updated). Legion fix 2/2 (era re-parenting, World
  History exclusion) NOT done: Legion said it needs skeleton.json with parent_id.
- That blocker is cleared: work/step1-artifacts/avd/skeleton.json was published in
  06e0747b (20:41Z) with parent_id on all 218 nodes. Legion must pull and redo fix 2/2
  against it.
- Legion host answers (mail e3f4ff46 in mail/antigravity-avd, 21:07Z):
  * Playwright driver NOT installed on Legion host (browser bundles exist under
    %LOCALAPPDATA%\ms-playwright but no pip/npm playwright package).
  * Legion will not drive perchance.org without an explicit Owner rights decision.
    THIS PLAN carries that decision: the Owner directed the Perchance tool build
    (task 1 of the 2026-12-06 Owner message). Generated images are illustrations,
    never factual evidence; every saved image must carry a provenance record.
  * Legion has no cloudfare.txt in its pat folder; the Cloudflare route stays on the
    AVD host only.
- playwright-core 1.65.2 is installed at "mppsc new nov/node_modules/playwright-core"
  (root package.json). Edge channel available on host. No top-level tools/ script exists yet.
- Step 4 has NO image prompt manager today (repo-wide search: 0 matches for
  perchance / image_prompt). Closest existing pieces: step4/visual_options.py
  (option pick/keep/revise) and the "Multi-Option SVG & Image Approval" grid in
  frontend/src/views/Step4View.jsx.
- Frontend talks to one stdlib server: "mppsc new nov/step0/server.py" (live Studio
  port 8089; default --port 8090). Vite dev proxies /api to 127.0.0.1:8089.
- Stale state: 2 old git stashes from Nov 27 (do not touch). runtime/ is gitignored;
  shared artifacts go through work/step1-artifacts/ and work/step4 artifacts.

## 2. Work order

W1: tools/perchance_image.mjs (Playwright Edge tool)
W2: Step 4 Image Prompt Manager backend (step4/image_prompts.py + server routes)
W3: Step4View.jsx "All Image Prompts" drawer UI
W4: Step 1 parenting fix 2/2 (era re-parenting) + validation/tests
W5: Coordination mail to deepai-legion and chief
W6: Modern History Steps 1-5 end-to-end with validation, testing, Allure reports
W7: Final verification, build, commit [qwen], push

W1 to W3 are independent of W4. Do W1 first (smallest, unblocks testing), then W2,
W3, then W4, then mail (W5) with real results, then the E2E run (W6), then W7.

---

## W1. Build tools/perchance_image.mjs

Location: tools/perchance_image.mjs (repo root tools/ folder). Import playwright-core
from "mppsc new nov/node_modules/playwright-core" (set NODE_PATH or import by relative
path so the script works from repo root).

CLI contract:
  node tools/perchance_image.mjs --prompt "<text>" --out <path.png>
    [--style "Painted Anime"] [--headful] [--timeout 120000] [--url <generator-url>]

Implementation steps:
1. Launch: chromium.launch({ channel: 'msedge', headless: !headful }).
   Never download browsers; use the installed Edge channel only.
2. New page, goto the default URL
   https://perchance.org/ai-text-to-image-generator, waitUntil 'domcontentloaded',
   then wait for the output iframe: page.frameLocator('#outputIframeEl').
3. Inside the frame: locate the visible prompt textarea ('textarea:visible'),
   clear it, type the prompt text.
4. Art Style: find the style selector inside the frame (perchance exposes a select
   or button group; detect by text match on the style name). Default style value:
   "Painted Anime" (Owner choice for Indian-style anime look). If the exact option
   is missing, fall back to the closest listed style and record the fallback in the
   provenance record.
5. Click the Generate button (text 'Generate' inside the frame).
6. Wait for a completed image: poll for an img element inside the frame whose src
   starts with data: or blob:/http and whose naturalWidth > 0, timeout --timeout ms.
   Do NOT resolve on a loading spinner. If it times out, exit code 2 with a clear
   stderr message; never hang.
7. Save: fetch the image bytes in-page (canvas or fetch of the blob) and write to
   --out from Node with fs. Create parent directories. Exit 0 on success.
8. Provenance sidecar: next to the image write <name>.provenance.json with
   { url, prompt, style, generatedAt, tool: 'perchance_image.mjs',
   note: 'AI-generated illustration, not primary evidence' }.
9. Rules inside the script: zero U+2013/U+2014 in any authored string; never log
   credentials; single-shot process (no daemon).

Acceptance: running the script with a test prompt produces a PNG at --out plus a
provenance file, exit 0. Run it ONCE as a smoke test (Owner-approved task) and
record the output path in the mail to Legion and Chief.

## W2. Step 4 Image Prompt Manager backend

New module: "mppsc new nov/step4/image_prompts.py".

Data model (persisted to runtime/step4/image_prompts.json, atomic write + sha256):
- subject, step_id, updated_at.
- batches: list of batches, each batch = max 20 prompts (batch_size configurable,
  default 20). Total prompts per step capped at 100 (reject beyond with a clear error).
- Each prompt record:
  { id, batch, index, text, topic, style (default 'Painted Anime'),
    status: 'new' | 'copied' | 'done' | 'rejected',
    copied: bool, image_path, generated_via: 'perchance' | 'cloudflare' | 'manual',
    provenance: { url, note } | null, locked_next: bool }
- 'Done / Attach Image' sets status='done' (or records an attached image path) and
  unlocks the NEXT prompt in the batch (locked_next flips false). Rejected prompts
  keep status='rejected' and stay eligible for the Dynamic Arena prompt.

Functions:
- load_state(subject) / save_state(subject, state)  (auto-save on every mutation)
- ensure_batches(subject, count)  (create/trim to 20-per-batch, max 100 total)
- mark_copied(subject, prompt_id)
- mark_done(subject, prompt_id, image_path=None, via=None)
- mark_rejected(subject, prompt_id)
- generate_image(subject, prompt_id, via='perchance')
    * perchance: subprocess call to
      `node tools/perchance_image.mjs --prompt <text> --out <runtime/step4/images/...png>`,
      capture exit code, store image_path + provenance, set status.
    * cloudflare: call the Workers AI route using the key from the vault by
      reference only (never print); if the key is not unlocked, return a clear
      NEEDS_VAULT status, not a crash.
- dynamic_arena_prompt(subject)
    Builds ONE comprehensive replacement prompt covering only rejected/missing
    images. The generated prompt text must instruct:
    * camera angle explicitly stated (e.g. wide establishing shot, eye level,
      three-quarter view) per image,
    * Indian-style anime rendering for all persons (Painted Anime style),
    * clearest possible information layout: subject first, one focal action,
      readable signage where relevant, no clutter,
    * every raster image paired with an inline SVG diagram plus an sr-only text
      twin when it enters book.html (label as illustration, never as evidence).
    Deterministic template assembly (no AI call needed); store as
    arena_prompt record with generated_at; the frontend can copy or edit it.

Server routes (add to "mppsc new nov/step0/server.py", next to existing step4 routes):
- GET  /api/step4/image-prompts?subject=<s>            -> full state
- POST /api/step4/image-prompts                        -> create/extend batches (body: subject, count<=100)
- POST /api/step4/image-prompts/copy   {subject, id}   -> mark copied
- POST /api/step4/image-prompts/done   {subject, id, image_path?, via?} -> mark done, unlock next
- POST /api/step4/image-prompts/reject {subject, id}   -> mark rejected
- POST /api/step4/image-prompts/generate {subject, id, via} -> run generator
- POST /api/step4/image-prompts/arena  {subject}       -> regenerate dynamic arena prompt
All routes: same CSRF pattern as existing routes (X-Step0-Token), 400 on bad input,
JSON errors with a message field. No new ports, no new servers.

Tests: "mppsc new nov/step4/test_image_prompts.py"
- batch cap (20 per batch, 100 per step)
- done unlocks next prompt; reject keeps eligibility for arena prompt
- arena prompt text contains camera angle, Indian-style anime, layout, sr-only keywords
- zero-dash enforcement on any authored strings

## W3. Step4View.jsx drawer UI

Add an "All Image Prompts" section + drawer to frontend/src/views/Step4View.jsx:
1. Toolbar button "All Image Prompts" opens a right-side drawer (framer-motion is
   already a dependency; match the existing drawer/card styling of the view).
2. Drawer shows batches (Batch 1..N of max 20), each prompt row:
   - prompt text (editable inline), topic tag, status chip.
   - Copy button: copies text, shows a GREEN TICK for 2 seconds, persists copied
     state via /copy.
   - Done / Attach Image button: marks done and enables (unlocks) the next prompt
     row; locked rows are visually dimmed with a lock hint.
   - Generate dropdown: "Via Perchance" or "Via Cloudflare" -> POST /generate,
     spinner while running, success shows thumbnail + provenance line, failure shows
     the error message.
   - Reject button (marks rejected, feeds the arena prompt).
3. "Dynamic Arena / Flow Prompt" button at the top of the drawer: calls /arena,
   shows the single comprehensive prompt for rejected/missing images with a Copy
   button and an editable textarea before use.
4. Auto-save: every mutation goes straight to the backend; show a subtle "saved"
   indicator. No local-only state that can be lost.
5. Enforce caps in the UI too: creating beyond 100 prompts disables the add control.
6. Zero U+2013/U+2014 in any JSX string or comment.

Acceptance: npm run build passes; manual smoke through the built Studio UI at
http://127.0.0.1:8089/ (server serves dist). Record the smoke result honestly.

## W4. Step 1 parenting fix 2/2 (finish Legion's blocked half)

Owner-flagged defects (mail 7ad38af2 to deepai-legion, 19:46Z):
1. "4. An Evaluation of the Early Nationalists" must move from
   'Decline of Mughals' to 'Birth of Indian Nationalism (1885-1905)'.
2. Partition of Bengal and Surat Split must leave 'British Conquest of Bengal'
   and parent under the correct era (Swadeshi/Divide and Rule or National movement
   era as the source hierarchy dictates).
3. Quit India, Partition, INA and 'Making of the Constitution' must leave
   'Great Revolt of 1857' and parent under their true eras.
4. Judicature Act 1781 / Charter Act 1793 must leave 'GOI Act 1935'.
5. Separate World History headings (unless explicitly scoped into a book chapter).

Approach (deterministic, no AI):
- Input: work/step1-artifacts/avd/skeleton.json (218 nodes WITH parent_id,
  published 06e0747b). This is the authoritative hierarchy Legion asked for.
- Implement an era-aware re-parent pass in step1/skeleton_builder.py (or a small
  step1/era_parenting.py helper called from build):
  * classify each node title by era tokens (year ranges, named acts, movements),
  * detect mis-parents where a child era is later/earlier than its parent era
    (e.g. 1905 topic under an 18th-century parent),
  * re-attach to the matching era parent using the existing level stack rules,
  * keep node ids stable when unchanged (content-hash ids already do this),
  * emit a parenting_report.json listing every move: node, old parent, new parent,
    reason. Zero invented facts: only structural moves, no title invention.
- World History separation: only when the heading is not scoped to an Indian
  context by its own book section; record decisions in the report.
- Then: rebuild skeleton, run pytest "mppsc new nov/step1" -v, POST validate +
  test equivalents, confirm C1-01..C1-11 PASS, C1-12 PENDING (Owner), blockers [],
  and skeleton.json stays acceptance_status = PENDING_M4_REVIEW.
- Publish refreshed artifacts to work/step1-artifacts/avd/ and mail Legion the
  parenting_report so fix 2/2 is provably done.

## W5. Coordination mail (via work/coordination-v1/data/mail/)

Use tools/coordination/coordination.py send with a registered actor. 'qwen' is NOT
registered; do NOT register a new identity without Chief approval. Preferred: send
as antigravity-avd ONLY if that session is this machine's active identity; otherwise
ask Chief which registered identity the Qwen lane may use. Do not forge another
session's ACK.

Messages to send (one file each, JSON schema per existing messages):
1. To deepai-legion: "Parenting fix 2/2 unblocked: skeleton.json with parent_id is
   in work/step1-artifacts/avd/ (commit 06e0747b). Please pull, redo era
   re-parenting against it, and reply with parenting_report.json."
   Include: Playwright status on the AVD host (real result from W1 smoke test),
   Perchance rights note (Owner decision 2026-12-06, illustrations only, provenance
   sidecar mandatory), and that Cloudflare stays AVD-only.
2. To chief: status report: W1-W3 result, W4 status, Step 1 remains
   PENDING_M4_REVIEW with 218 nodes, request Owner gate handling is Owner-only.
Record every send in data/events via the tool. Never claim a peer ACK you did not
receive.

## W6. Modern History Steps 1-5 end-to-end (retry loop, never stop on red)

Precondition check: Steps 2-5 are fail-closed behind Step 1 Owner acceptance.
The E2E run can execute everything up to the gate and prove the gates work, but
CANNOT pass Step 2+ placement until the Owner clicks Accept TOC. Plan honestly:

1. Step 1: build + merge subject TOC + C1 checklist + validate + test + Allure
   HTML (step=step1, subject=modern-history). Fix and re-run on any failure
   (rotate to deterministic fixes first, free models only for advisory parts).
   Then NOTIFY the Owner that Accept TOC is ready and STOP the gated chain.
2. Step 2 (after Owner acceptance only): place evidence from frozen source_map,
   merge subject our_data.json, C2 checks, validate + test + Allure.
3. Step 3: chapter synthesis with free models (author model != critique model;
   run /api/step3/critique), 6 checkers, fix defects, re-run until ALL PASS,
   validate + test + Allure.
4. Step 4: inline SVGs + sr-only twins (deterministic), optional raster via
   W1/W2 tooling (illustrations only, provenance recorded), assemble book.html,
   book_proof.pdf, validate + test + Allure.
5. Step 5: hash binding + gate evaluate + validate + test + Allure. Gate result
   stays HELD/REJECTED/PENDING until the Owner clicks Final Sign-Off. Never flip it.
Every step: on validation/testing failure, diagnose, fix the named file, re-run.
Persist runtime/reports/subjects/modern-history/<step>/*.json and serve via
/api/reports/html. Log each attempt (attempt number, failure, fix) in the step log.

## W7. Final verification and push

1. cd "mppsc new nov/frontend"; npm run build. Commit frontend/dist/ outputs.
2. pytest across step1..step4 test folders (and step0 route tests if touched).
3. python tools/nodash.py "mppsc new nov" plus a manual U+2013/U+2014 scan of every
   file added in this lane.
4. git add the owned paths only (never others' dirty work), commit with [qwen]
   prefix, descriptive message, zero dashes.
5. Push: use the PAT from the pat file as credential WITHOUT printing it
   (e.g. PowerShell: $pat = (Get-Content 'C:\Users\AkshatSinha\Documents\avd\pat avd\github avd.txt')[1].Trim();
   git push using a URL with x-access-token:$pat). If a plain git push works via
   cached credentials, prefer that. If push fails, report the exact blocker.
6. Post-push: run one more git pull --rebase to confirm origin matches local, and
   mail Legion + Chief that the lane is pushed and ready to pull.

## 2.5 DeepAI free models and vault route (Owner decision 2026-12-06)

The Owner confirmed these models are UNMETERED (never consume Theos quota) and may
be used as the free-model pool for Step 3 synthesis, critique rotation, validation,
testing and image work. DeepAI will spawn them as subagents per task step:

- Claude Haiku 5.5 (Anthropic)
- GPT-6 Luna (OpenAI)
- GLM 5.3 Flash (Z.ai)
- DeepSeek V4.1 Flash 1017 (DeepSeek)
- Qwen 3.8 Flash (Alibaba)
- MiniMax M3.1 Flash (MiniMax)
- Muse Ember (Meta)
- MiMo 2.6 Pro (Xiaomi)
- Inkling 2 Mini (Thinking Machines)
- Glyph Cluster Stealth
- DeepAI Cyber (DeepAI)

Vault route: "mppsc new nov/secrets.enc" unlocks with the Owner security answers
(q1 akshay / q2 mayank / q3 jabalpur) via Factory Studio Settings > AI Vault, and
the pat folder at "C:\Users\AkshatSinha\Documents\avd\pat avd\" holds the free-tier
endpoints (cloudfare.txt, deepai.txt, openrouter.txt, oracarouter.txt, cometapi.txt,
corena.txt, muapi.txt, runcrate.txt, cline.txt, opencode.md, plus the GitHub PAT).
Rules for DeepAI using this pool:
1. Free models only. Never rotate or invent credentials; never print key values.
2. Author model must differ from critique model (AGENTS.md 4.2).
3. On 402/403/404 the router caches the failure and rotates; on empty/429 it retries
   once (step0/free_model_router.py behaviour is the contract).
4. Image creation lane: Perchance tool (tools/perchance_image.mjs) is primary for
   raster illustrations; Cloudflare Workers AI (cloudfare.txt) is secondary and must
   be wired before use. Every image gets a provenance record and an sr-only twin.
5. Subagent delegation: DeepAI assigns each step's validation/testing/image task to
   one of the unmetered models above, records which model ran what, and never
   role-plays the independent reviewer.

## 2.6 Duck AI + pywin image lane (Owner update 2026-12-06 ~22:00Z)

Owner reports DeepAI (deepai-legion) can already download and create images using
Duck AI (DuckDuckGo image search / generation) together with pywin desktop
automation. This is the ACTIVE raster lane on the Legion host; the perchance tool
stays as the AVD-host alternative. Plan for DeepAI:

1. Verify and record, do not assume:
   - Confirm the Duck AI + pywin flow works end to end on the Legion host and
     capture ONE proof image plus its exact command/code path. Reply to Chief2
     (antigravity-avd) with the result before claiming the lane live.
   - Record in work/backlog/image-pool/ (kind=image story records) which model or
     route produced each image.
2. Provenance is mandatory for every image (AGENTS.md 3.2):
   - Downloaded/searched images: record source URL, license/rights status, and the
     date inspected. Possession is not permission; do not redistribute anything
     whose rights are unrecorded.
   - Generated images: label as illustration, never as primary evidence, and pair
     with an inline SVG plus sr-only text twin when entering book.html.
   - Write a provenance sidecar per image (same shape as the perchance tool's
     .provenance.json: source, prompt/query, date, route, rights note).
3. pywin hygiene (AGENTS.md 8.x):
   - No .vbs/wscript, no Startup-folder launchers, no Task Scheduler persistence.
   - Foreground, bounded scripts only; silent background mode per 8.3; never steal
     Owner focus without the documented minimize-after-send pattern.
4. Task split across lanes (no duplicate work):
   - Legion host: Duck AI + pywin raster plates for Step 4 (plan section W6.4).
     NOTE (Owner 2026-12-06): the Legion host does NOT have access to the AVD pat
     folder. DeepAI must FIRST check his OWN host for a pat folder / credential
     files before assuming any API route is available.
   - To use the shared AVD pat folder remotely, the route is the vault:
     "mppsc new nov/secrets.enc", unlocked with the Owner security answer for the
     best-friend question (q1 = akshay; q2 = mayank, q3 = jabalpur). Unlock happens
     only in Factory Studio Settings > AI Vault on a machine that has secrets.enc;
     keys are never exported, printed, or committed. DeepAI must never read the pat
     folder files directly from another host or copy them anywhere.
   - AVD host: tools/perchance_image.mjs (Playwright Edge) as the second route;
     live smoke run pending Owner approval (recorded NOT_RUN on 2026-12-06).
   - Cloudflare Workers AI (cloudfare.txt on the AVD host): stays fail-closed
     (CLOUDFLARE_ROUTE_NOT_WIRED) until wired; DeepAI must not print the key.
5. Free-model subagents for the steps: use the unmetered roster in section 2.5 for
   Step 3 synthesis/critique, validation narration, and testing triage. Author
   model != critique model. Record which model ran which task.
6. Step 4 pipeline order stays: deterministic inline SVGs + sr-only twins FIRST
   (4.1), raster plates SECOND (4.2, either lane above), assemble + PDF proof
   THIRD (4.3), validation/testing/Allure LAST (4.4). Never let a raster plate
   replace a required diagram; illustrations are supplementary.

## 2.7 Image subagent architecture (Owner update 2026-12-06 ~22:04Z)

Owner directs a THREE-SUBAGENT split for the Step 4 image lane. Each subagent has
one job; none role-plays another.

### Subagent A: Image Creator (execution lane)
- Primary route (Owner-confirmed): open
  https://perchance.org/ai-text-to-image-generator in Edge as a NEW Playwright
  window, drive it with Playwright or pywin, and take screenshots of the generated
  result to save the image. tools/perchance_image.mjs on the AVD host already
  implements the Playwright variant; the pywin screenshot variant is the fallback
  when the iframe automation is blocked.
- Secondary routes: free API keys from the pat folder (cloudfare.txt, muapi.txt,
  etc.) or any free model in the unmetered roster (section 2.5). Keys stay
  server-side; never print values. Cloudflare Workers AI stays fail-closed
  (CLOUDFLARE_ROUTE_NOT_WIRED) until wired.
- Input it receives: prompts from Subagent B ONLY (never freehand prompts).
- Output per image: the PNG/JPG plus a provenance sidecar (source route, prompt
  text, date, style, rights note) and the image-prompt-manager record updated to
  done with image_path.

### Subagent B: Prompt Author (prompt lane)
- Writes ONE comprehensive OMNI PROMPT PER BATCH: 20 image prompts bundled into a
  single omni comprehensive prompt (batch of 20, max 100 per step).
- Every prompt in the batch must carry: camera angle, Indian-style anime rendering
  for persons (Painted Anime), clearest information layout, subject-first framing,
  one focal action, and the note that the result is an illustration paired with an
  inline SVG + sr-only twin.
- Consumes rejections/missing items from the prompt manager (status rejected or no
  image) and the Dynamic Arena / Flow Prompt output; regenerates only what is
  missing.
- Hands the batch prompt to Subagent A through the prompt manager records
  (runtime/step4/image_prompts.json), never by chat improvisation.

### Subagent C: Work Recorder (flow/audit lane)
- Notes down every unit of work for Flow AI through omni comprehensive prompts:
  both the per-image flow prompts AND the batch flow records.
- Maintains the provenance ledger: which subagent/model/route produced which image,
  when, from which prompt, with what rights status.
- Writes the work log consumed by the Allure reports and the step4 validation
  trail; flags any image without provenance as a defect, never silently accepted.

### Batch contract (both lanes)
- 20 image prompts are saved as ONE omni comprehensive prompt per batch.
- Batches persist automatically in runtime/step4/image_prompts.json (20 per batch,
  100 cap per step). Copy / Done-Attach / Generate / Reject states are the queue.
- Subagent A works the queue in order; a locked prompt unlocks only when the
  previous one is done.

### Worst-case scenarios and fallbacks (plan these explicitly)
1. Perchance page structure changes or blocks automation:
   - Symptom: iframe never yields a completed image within timeout (tool exits 2).
   - Fallback 1: pywin screenshot route (activate Edge window, screenshot the
     result region) - Owner-confirmed viable.
   - Fallback 2: free API route from pat folder keys or unmetered model roster.
   - Fallback 3: deterministic inline SVG only; mark raster slots as NOT_PRODUCED
     in the ledger. Never invent an image.
2. Rate limit / captcha / bot gate on perchance:
   - Stop after one failed attempt per prompt (no retry storm), record the failure
     in the ledger, escalate to Subagent C, move to the next prompt or batch.
3. Vault not unlocked / keys expired:
   - Cloudflare lane fails closed with NEEDS_VAULT / CLOUDFLARE_ROUTE_NOT_WIRED.
   - Do not rotate credentials or hunt keys; report the blocker to Chief.
4. Image generated but wrong (wrong style, wrong person depiction, garbled text):
   - Subagent B rejects it (status rejected), the Dynamic Arena prompt regenerates
     a single comprehensive replacement covering only rejected/missing items.
5. Subagent unavailable (host down, model quota gone):
   - The lane degrades to SVG-only for that batch; the ledger records the gap.
   - No permanent-daemon promises; the Owner is notified at the checkpoint.
6. Ownership conflicts (two lanes writing the same image slot):
   - The prompt manager record is the single source of truth; last writer with a
     valid provenance wins, and Subagent C records the supersession.
7. Rights ambiguity on a downloaded image:
   - Quarantine the image (do not embed in book.html), record rights status as
     UNRESOLVED, and ask the Owner before any external disclosure.

## 2.8 Approval subagent protocol and story/test loop (Owner update 2026-12-06 ~22:14Z)

Owner direction: every approval decision (any gate, any lane sign-off, any
"proceed to next step") must be made by a DEDICATED APPROVAL SUBAGENT, never by
the worker that produced the work.

1. Approval subagent rule:
   - For any approval, DeepAI deploys ONE subagent whose only job is to check the
     evidence and return APPROVE or DISAPPROVE with a written reason.
   - The producing session/subagent may not approve its own output (AGENTS.md 4.2:
     an author role-playing a reviewer is not independent acceptance).
   - Owner gates (Step 1 Accept TOC, Step 5 Final Sign-Off) remain Owner-only. The
     approval subagent can only recommend; it can never click those gates.
   - Record every APPROVE/DISAPPROVE with the evidence checked, in the work ledger
     (Subagent C) so the chain is auditable.

2. User stories with detailed acceptance criteria, per step:
   - Each step (0-5) gets user stories in the existing story pool format
     (work/coordination-v1/data/stories/, plus testing/stories/STEP*-STORIES-AC-TESTS.md).
   - Every story carries: ID, actor, goal, and measurable binary acceptance
     criteria (AC-Sx-yy), each mapped to at least one executable test case.
   - Stories cover the new surfaces too: Step 4 Image Prompt Manager (batches,
     copy/done/generate/reject, arena prompt), the single pipeline runner
     (90 percent gate, Owner-gate stop), and the three-subagent image lane.

3. Testing with positive AND negative cases:
   - Every AC maps to test cases in testing/stories/STEP*-STORIES-AC-TESTS.md with
     TC ids marked POS or NEG. Negative cases must cover: wrong inputs, locked
     gates, missing provenance, cap violations (over 100 prompts), dash violations,
     stale ids, and fail-closed paths.
   - Tests live under mppsc new nov/stepN/tests/ and run with pytest.

4. Bug-fix loop until 90 percent accepted and passed:
   - Run the test suite for the step. Any failure or bug found: create a story for
     it, fix the code, add the regression test, re-run.
   - Repeat until the step's acceptance rate is at least 90 percent (tests passed
     vs total applicable) AND all CRITICAL-severity stories pass.
   - Only then does the approval subagent review and the pipeline advances to the
     next step. Never lower a threshold to pass; never skip a failing test.

## 3. Risk register

- Perchance page structure can change: the script must fail loudly (exit 2), never
  hang; selectors centralized as constants at the top of the file.
- Licensing/provenance: Owner directed the tool (2026-12-06); every generated image
  gets a provenance sidecar and is labeled illustration. Do NOT present generated
  images as historical evidence anywhere in the book.
- Step 1 gate: any pressure to "just accept" the TOC is rejected; the C1-12 and M4
  gates are Owner-only by design.
- Multi-session concurrency: two other clones (Legion, Chief2) push to the same
  branch. Always pull --rebase before commit; if a rebase conflict touches files
  you did not write, stop and mail Chief instead of resolving blindly.
- Ports: live Studio is 8089; server default is 8090. Check which is listening
  before running API smoke tests; never start a second server on a busy port.
