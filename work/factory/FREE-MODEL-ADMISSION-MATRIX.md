# Free Model Admission Matrix

Status: CURRENT FOR THIS WORKSPACE

Recorded: 2026-11-18

No inference probe may run before price and permission checks for its route. A model name in a catalogue is discovery evidence, not authorization.

## Admitted routes

| Route | Family | Roles used | Admission basis | Limits |
|---|---|---|---|---|
| `deepai/deepseek-v4.1-flash` | DeepSeek | Main Architect, authoring, structuring, integration | Owner constraint records this route as free for this workspace | Context and output limits not independently measured in this session |
| `deepai/qwen-3.8-flash` | Qwen | Independent source review, teaching challenge, technical review | Owner constraint records this route as free for this workspace | Context and output limits not independently measured in this session |

Both routes are used through the app-owned delegation system. The live catalogue confirms their availability in the DeepAI provider with the inherited model `deepai/deepseek-v4.1-flash`.

## Not admitted for delegated work

The live catalogue lists many additional DeepAI, Cline, Antigravity and other routes. They remain `NOT ADMITTED` for this factory unless all of the following are recorded:

1. Exact provider and model ID.
2. Observation time.
3. Zero-cost evidence for input, output, reasoning, cache, image, tool and search components as applicable.
4. Usable context and output limits.
5. Quota and reset behavior.
6. Required tool and vision support.
7. Disclosure permission for the material to be sent.

In particular, metered child routes are not admitted. Kimi K3.1 Pro and similar named metered routes must not be selected.

## Independence notes

- The source reviewer ran on Qwen, a different family from the DeepSeek authoring route.
- The phase architect and Auditor 2 also ran on Qwen. All three review lanes are therefore Qwen-family, so independence is family-level and nominal, not institutional separation.
- `AUD1-H1858-R1` was an open-book review of the packet, not a blind-first review. That limit is recorded in the review record and the decision record.
- Model-family separation reduces correlated error. It does not guarantee neutrality or replace source inspection.
- The reviewer did not author the packet and did not edit the reviewed files.
- The Main Architect cannot turn a reviewer verdict into a release approval.
- A reviewer cannot accept its own authored artifact.

## Fallback rules

- On 429, timeout, provider outage, retired route or context overflow: freeze the job, preserve files and record the trigger.
- Switch only to another admitted route.
- Never silently pay.
- Never remove a free suffix.
- Never use a hidden router as a substitute for a known reviewer family.
- If no admitted route is available, mark `FREE_CAPACITY_UNAVAILABLE` and continue independent local work.

## Calibration status

| Test | Method | Result |
|---|---|---|
| Unsupported Section 41 assertion | Source reviewer checked the packet and opened pages | `RECORDED` in `AUD1-H1858-R1` at packet SHA `3b424cfa010f98c83fe3839db09ecb24f00aacb17e159615d1cd6af2c1ea8183`. No Section 41 claim was admitted. This is not a pass in this matrix. |
| Wrong edition or locator | Hash and page-pair check | `RECORDED` in `AUD1-H1858-R1` at review basis `d1ef3efd8508fe10cf91ebb1b0cc46b047159da4315ad0ff971219a771b83d35`. Four hashes and page counts matched; 10 page pairs matched. Selected pages only. |
| Conflicting appointment and tenure account | CFR-03 check | `RECORDED` in `AUD1-H1858-R1` as `DETECTED` and quarantined. The r1 co-option clause that contradicted it was removed in r2. |
| Interrupted write | Bounded Pod 2 task with owned paths | NOT RUN for r1. Pod 2 completed its write; no interrupted-write test was performed. |
| Unseen transfer question | Auditor 2 probe | NOT RUN. Auditor 2 R1 assessed probe answerability but administered no probe. |

Calibration is not complete. Only the source lane has an actual independent result.
