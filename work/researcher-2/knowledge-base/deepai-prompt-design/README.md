# Plan for the comprehensive DeepAI prompt and free-only worker routing

## 1. What we are building

A comprehensive **prompt package**, not one giant chat message. The short entry prompt loads a small operating contract. Each worker receives its role, the relevant phase question set, the exact topic evidence/blueprint and a task checkpoint. Full context stays in durable files and is retrieved on demand. Completeness belongs to the package and workflow, not to the number of tokens pasted at once.

This folder delivers the design, model shortlist, original-phase question index, failover protocol and peer-consultation request. It does not deploy a scheduler, call a model, obtain peer agreement or certify live free access. The full executable/adapted master prompt should be finalized after the focused decisions in SEND-TO-CHIEF-AND-RESEARCHER1.md, not after another open-ended architecture cycle.

## 2. Chief's input materialization: now actually verified

Fetched factory branch at7a00809fa26a31c96ed48b5226cabb91b2ab50df. All13 files in the History1858 pack are byte-identical to ef0c20826039009ec496b7c8dc43320467c9b00b. The Gherkin example no longer demands Section41. This closes the earlier specific missing-pack concern at that revision, not all source/review gaps. The primary financial-rule question remains unresolved as the pack says.

The published master directive still contains TX1-TX8 notation. Treat it as example identifiers, not a compulsory count. Sprint planning before drafting is sensible. Planning has to include actual peer challenge and goal-to-evidence/test alignment, not only four markdown files with proposed acceptance criteria.

## 3. Proposed prompt-package structure

These are planned modules, not claims that all are written or runtime-tested:

| Module | Loads when | Purpose |
|---|---|---|
| START-HERE | New controller session | Goal, authority order, current phase/topic, actual capabilities, first safe action |
| CORE-CONTRACT | Every worker, compact | Question-driven behavior, evidence honesty, free-only/permissions, no self-acceptance, branch ownership |
| RUNTIME-AND-FREE-MODEL-ADMISSION | Startup and before provider switch | Discover supported tools/subagents/models, live prices/limits, tokenizer and access; fail closed on unknown cost |
| ORIGINAL-PHASE-INDEX | When routing work | References actual P0-P16 and intermediate phase question blocks; no invented checklist replacement |
| PHASE-PACKETS | Only active phase | Goals/questions, IF/ELSE/UNCERTAIN branches, prerequisites, outputs, review/return routes from approved architecture |
| ROLE-CARDS | Per task | Planner, sub-architect, source producer, author, visual worker, independent reviewers and integrator responsibilities |
| TOPIC-INPUT-MANIFEST | Per topic/task | Exact revision, source hashes, open questions, prerequisites, relevant passages, evidence limits |
| BLUEPRINT-AND-PEER-PROTOCOL | Planning/uncertainty | Propose appropriate approaches, request real peer challenge, revise decision with evidence and rationale |
| TEST-AND-BETTERMENT | Review/repair | Independently derived questions, actual execution, defect routing, repaired-revision retest |
| CONTEXT-RELAY-AND-FAILOVER | Handoff/resume | Small durable restart capsule, tool-state reconciliation, free-only equivalent-capability fallback |
| RELEASE-AND-REPORT | Accepted scope only | Offline/print checks, current review bindings, exact limits and owner release |

A proposed sub-architect does not need the whole architecture in its prompt. Give it the exact relevant phase block, topic charter, disputed question, candidate approach and evidence references. Its return must identify contradictions, recommended changes and tests, not reproduce the whole project. A peer gets sufficient evidence to challenge the decision; a source auditor must be able to open actual selected source pages.

## 4. The phases and blueprint are inside the package

PHASE-QUESTION-INDEX.json indexes21 entries in the original Kimi architecture: P0, P1, P1.5, P2, P2.5, P3, P4, P5, P6, P7, P7.5, P8, P9, P10, P10.5, P11, P12, P13, P14, P15, P16. It records source path, exact ref, hash and line ranges. Claude's architecture additionally separates P10-A validation and P10-B betterment. Final authority/crosswalk needs explicit confirmation; we must not merge differing stages silently.

The source question blocks remain the content. The index is navigation, not a newly generated list of shallow tasks. Each phase answers its goal questions, investigates self-inquiry, uses actual consultation when necessary, produces evidence-backed work, receives independent tests/betterment and returns to the earliest responsible phase on failure. Goals and even the selected blueprint can change transparently when evidence invalidates them.

Blueprint decisions follow learner needs and evidence. No forced traps, word/visual counts, fixed alternatives count or mandatory answer format. Provider context/resource limits require splitting work and relaying evidence, not truncating teaching or quietly narrowing the learner goal.

## 5. Context design

Keep the controller's active context to the governing contract, concise goal/status summary, dependency IDs and current decisions. Do not accumulate every worker transcript. Worker context contains only its current role/phase/task, needed topic material, unresolved findings and output contract.

Use the requested35000-token working cap only after checking the actual model and app limits. The usable limit is the smallest applicable model, provider, app, account and request limit, minus system/tool/history inputs and reserved response. A lower-limit fallback requires a smaller task, not blindly replaying the previous request. Do not assume every model has320000 tokens or that the chosen app exposes all advertised context.

Use the actual tokenizer/accounting if available. Unknown counts remain UNMEASURED; page/line counts are not measurements. Start a fresh worker before limits approach, preserving the goal/evidence ledger and a restart capsule. A large single phase may use many bounded tasks without limiting its total substantive depth.

## 6. Free-only model choices: evidence-backed shortlist, not a live guarantee

I inspected a pinned third-party model registry on GitHub and Cline's own source. MODEL-CANDIDATES.json records exact candidate IDs, zero text prices in the registry, URLs and role preferences. None is live-admitted, since the user's actual DeepAI/Cline account catalogs, quotas and provider prices are not accessible here. Prices and free promotions can change. A model family being available free on one provider does not make it free through another provider.

Proposed candidate allocation, all conditional on zero-cost admission and task calibration:

| Job | First candidate | Reason for trying it | Fallback candidates |
|---|---|---|---|
| Master architect / complex coordination | nvidia/nemotron-3-ultra-550b-a55b:free | Registry declares reasoning and tool support; test decomposition, conflicts and task routing | Nemotron3.5Lightning free, then Gemma4 31B free |
| Sub-architect / planner | nvidia/nemotron-3.5-lightning:free | Registry describes reasoning, coding and specialized-agent use; test faithful question-derived planning | Nemotron3Ultra free, then Gemma4 31B free |
| HTML, tests, integration | cohere/north-mini-code:free | Registry explicitly describes coding/agentic editing | Lightning free, then Ultra free |
| Source-image inspection / visual reasoning | nvidia/nemotron-3.5-super-vl:free | Registry describes visual reasoning; actual image transport/accuracy must be tested | google/gemma-4-31b-it:free, whose inspected manifest declares image input |
| Pedagogical peer | google/gemma-4-31b-it:free | Different-family candidate to challenge an Ultra/Lightning plan; actual teaching quality needs calibration | Ultra or Lightning free, subject to author/reviewer separation |
| Source auditor | Gemma4 31B free or SuperVL free | Needs actual source-page access and demonstrated locator/qualifier checks, not prestige | The other admitted vision-capable route |
| Integrity auditor | NorthMiniCode free, if not author | Actual executable tests and safe patches, not model assertions | Gemma or Lightning free with author separation |

These are **hypotheses of fit**, not benchmark claims of superiority or professional legal/history expertise. A model is not a source authority. Do not rename these OpenRouter IDs as Cline/DeepAI IDs without a verified mapping. An optional Cline route must use the actual account's current free-model listing; the inspected hardcoded fallback list is not live availability proof.

The emergency openrouter/free router is not the preferred independent reviewer: it can change the underlying model, and hidden identity cannot prove model diversity. Its smaller recorded output limit also matters. Use only if admitted and compatible, disclose resolved identity when available and preserve honest independence limits.

## 7. Admission before any model call

For every provider/model/account route require:

- Exact supported model ID and capabilities, including needed tool protocol, vision and usable context/output limits.
- Live zero input/output pricing plus zero reasoning/cache/image/tool/web/other applicable charges; no credit-consuming, subscription-required or paid endpoint hidden behind an advertised free model.
- Quota/rate/concurrency limits and reset time if exposed; otherwise mark unknown and start conservatively. Do not invent requests-per-day values.
- External source-disclosure permission and provider/data policy acceptable for the material. Source renders may be sent only when permitted; raw books never go wholesale into prompts.
- Small authorized capability probe and role-specific calibration, with recorded actual usage/cost where available. This is not a bypass for checking price before the probe.
- Explicit approved allowlist. Unknown/positive cost means NOT_ADMITTED; never silently use paid credit when a promotion ends.

Zero text prices in a GitHub registry are shortlist evidence only. The app's zero-price display or a locally forced cost estimate is not a billing control. Where the runtime cannot constrain paid routing/fallback or verify applicable price, do not dispatch automatically. Ask for a non-secret catalog/configuration export or operator confirmation; never ask for API keys, cookies or credentials in chat.

## 8. Calibration and why each model was chosen

Run the same small, authorized task set against proposed primary and backup routes before giving them consequential work:

- Planning: spot a mandatory-trap/word-count instruction conflicting with the question-driven goal; suggest a justified, non-formulaic alternative.
- Sources: detect the mislabelled Pandey file, edition mismatch, unsupported Section41 rule and an unsupported qualifier; cite only actual supplied evidence.
- Vision: identify printed versus PDF labels and read a selected clear page; refuse to reconstruct unreadable content. Use synthetic/public/permitted images only.
- Pedagogy: explain a misconception, then challenge it with a new scenario and admit uncertainty where evidence is missing.
- Coding: repair a small HTML/SVG defect without altering factual copy or unrelated files; run the check.
- Tool/recovery: handle an interrupted patch, duplicate job return, context boundary and stale source hash without double writing.

Evaluate factual support, instruction fidelity, uncertainty, tool correctness, readability and failure recovery. Record actual outcomes and reviewer rationale, not arbitrary numerical leaderboards. Model selection is task evidence plus current price/access, not just advertising or parameter count. Consult Chief/R1 using SEND-TO-CHIEF-AND-RESEARCHER1.md; their return is pending, not fabricated.

## 9. Switching when a model fails

Detailed behavior is in FAILOVER-AND-CONSULTATION.md. The promise is **prompt detection and checkpointed resumption on another admitted free route**, not instantaneous transfer of hidden model state. Native automatic switching must be implemented/supported by the app or a runner; a prompt cannot invent that facility.

If a model pauses or times out, a controller with independent liveness checks must notice. It selects a compatible, already-admitted backup, checks fresh price/quota, and resumes from a durable task capsule after reconciling whether the old worker actually wrote anything. No active keys or hidden chain-of-thought are needed in the capsule. No duplicate writer may remain alive.

If every compatible free route is unavailable, park that task with a clear status and continue local checks/other ready tasks. Do not silently pay, spin forever or label it completed. There is no honest guarantee of unlimited always-available free capacity.

## 10. How we finish the final comprehensive prompt

1. Confirm authoritative phase/curriculum references and scope with Chief/R1, using the existing documents instead of another framework.
2. Obtain non-secret live model/limit and native-subagent/failover capability information from the external runtime.
3. Lock a free-only candidate allowlist only after admission; run authorized role calibration and record primary/backup rationale.
4. Write the master entry, compact shared contract, phase packets, role cards, peer request/return, recovery and release instructions. Use stable paths/hashes; do not duplicate whole architecture into every worker.
5. Dry-run a plan/peer disagreement/repair flow on1858, deliberately inject context overflow/provider loss/paid-fallback attempts, and test restart without duplicate writes or lost evidence.
6. Independent review of the prompt package itself: does it preserve open questioning, actually require peer evidence, block paid routes and resume honestly? Repair and retest.
7. Deliver the versioned prompt package plus a small copy-ready startup prompt. Report exactly which external-runtime checks remain NOT_RUN.

The result should let DeepAI ask, plan with peers, produce, independently test and improve through the existing phases. It should not declare success from a SpecKit folder, a mocked subagent exchange or an answer key.
