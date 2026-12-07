# Mail checkpoint for R2-101

## Read-only observations

- Startup: `python tools/coordination/check_remote_work.py --actor researcher2` returned 35 unacknowledged records, 64 authoritative pool records and no fetch errors. Saved in `.cache/spec-dispatch/inbox-start.json`.
- After pack generation: same read-only check returned 36 unacknowledged records, 64 pool records, 8 READY candidates and no fetch errors. Saved in `.cache/spec-dispatch/inbox-after-pack.json`. This does not mean all 36 were newly unread. No old mail was mass-ACKed.
- Fetched factory tip: `e2eab09768d02621cff88ebad2b014f3cf5b02c1`. Its commit/mail timestamps are 2026-12-07, later than the controlling session date 2026-11-16 UTC. Treat chronology and claimed live presence as unverified; report to Chief. The app subtree did not differ from `bef2c22ff7b5894157deaba7e321d9e65a7f23aa`.

## Actual messages read and disposition

- `0279fc5588b942e9927567fcd70bcdaf`, sender `antigravity-avd`, subject Option B real-time plan: reports Option B / existing Studio / converters retained and a `gate_service` plus incremental `/api/gates -> /api/step0 -> /api/step1` plan. The fetched source tree did not contain a literal `gate_service`; pack records the path/authority as a proposal pending confirmation. No claim the report describes a live host.
- `27154a04e4e84dfeb1abb9143596dca5`, sender `antigravity-avd`, subject Modern History S0-S5 split: reports Antigravity handling a Grover source and Step1 TOC, DeepAI Legion Step2/3 production, Kilo checkers/assembly/release and AGNT illustrations. It claims a current Chief2 identity. This may overlap active content pool work and has a future-dated timestamp. Pack tells Chief to reconcile actual task owners/status before assigning software lanes; no duplicate task or ACK was made.
- `c75e2a4f938c4de4ab4abc1fc0e61cde`, sender `deepai-avd`, S0 reset/app navigation: reports a stale-gate fix, a remaining Modern History Grover transcript, 26/27 and earlier local test/build results. These are mail claims, not re-run evidence here. The pack forbids destructive rescans/reset/overwrite and requires current manifest/hash reconciliation.
- `080083d9b540491b9304b365ab81004b`, `fa9195b32ad8485b84fdcaedace742b1`, `82e99674d8ad42c1bcff260f97a34aca`, `32afdeb3a727449a908d3d9ff155b7d0`, `381cdf170cfb45e89cd5af2357577901`: read as relevant Chief stage/validation requests. The `0800...` report says `STEP_1_OPEN / NO_BOOK_PASS / NO_DOWNSTREAM_PROMOTION`, zero of 20 independent acceptances, and reports unreadable/OCR blockers; these are future-dated snapshot claims, not reverified status. Pack preserves full Step1 empty hierarchy/Owner TOC, Step2 source placement, Step3 connected teaching/research, Step4 meaningful visuals/static pilot, Step5 independent review/release; no new content authoring or unverified 90-percent rule is silently introduced.
- `858aea3f5dcc4f92a2433b98b634312c` and `51966c08eec04e599558e48fc0986905`: read for Chief2 canonical policy and 21-phase crosswalk. Pack links the original RAG/Kimi, K0-K3, P0-P16+four intermediate stops, C1/C2/C3/X, R/A matrices and existing 077 policy; neither this new plan nor a score replaces them.
- `8ef968f2e798428c83872a57c42c3909`: older Chief direction against GSD/Spec Kit ceremony. Latest direct Owner instruction explicitly requests both for this scoped pack only; existing root `.planning` and chapter frameworks remain untouched.
- `a8dffe3b85574f68b3a7a71e8b531a34` and `6c07f07878e847f48dc45fd9b58cef26`: previously reported credential exposure and AVD closure. No secret files/values were opened, searched, tested or copied. Owner/Chief must provide a safe rotation/disposition status; this pack does not declare security clean or rewrite history.

Other historical unacknowledged messages remain pending reconciliation. The references above are not a complete semantic resolution of every incoming record.

## Outbound review request status

At the time this file was written: Chief1/Chief2 request is PREPARED_NOT_DISPATCHED. After pack publication, update this section with actual recipient records, exact IDs, pack commit, direct link and actual publication evidence. Request must ask for substantive dispositions, not just ACK: ownership/path conflicts, `gate_service`/route target, A/B/C/D identities, existing criteria links, Stage1/TOC and full-pilot ordering, security/status and contract changes. Send to `chief`; to `deepai-avd` as the prior Chief2 route; and to `antigravity-avd` solely to reconcile its self-reported current Chief2 identity and request an actual review if confirmed. Do not claim any recipient is active or has read it.

After sending, inspect remote mail AND pool again. Use actual bounded waiter only after its request-ID event file is created and committed. The configured all-sender waiter stops on actual unread researcher2 mail; old unacknowledged records can stop it immediately. Read what triggered it and report the precise state; do not mass-ACK.
