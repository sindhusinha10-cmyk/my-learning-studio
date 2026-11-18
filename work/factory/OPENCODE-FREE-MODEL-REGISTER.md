# OpenCode Free Model Register

Status: OBSERVED SNAPSHOT, NOT AN APPROVAL
Date: 2026-11-18 (IST)
Time: 13:21 IST
Source: user-provided OpenCode free-model listing capture
Verification: no OpenCode API call was made. Entitlements, quotas, licences, retention terms, and availability are UNCONFIRMED.

## Provider status on 2026-11-18

This is the shared status line for both registers.

| Provider | Free model surface observed | Image-output model | Status on 2026-11-18 |
|---|---|---|---|
| OpenRouter | 14 text, 1 image, 2 speech, 4 decision, 3 embedding, 1 rerank | Recraft V4.1 Flash V2 (free), expires 2026-11-28, exact model ID unconfirmed | OBSERVED, NOT ADMITTED |
| OpenCode | 12 free model IDs in the supplied list | None in the supplied list | OBSERVED, NOT ADMITTED |

Neither provider is a production dependency. Neither listing has been tested against a live key. No model from either register may be used for released content until entitlement, licence, retention, and output rights are recorded.

The separate Gemini image finding is unchanged: the observed image quota is 0/0, so that key cannot generate images.

## Why this record exists

This register preserves the exact OpenCode model names and IDs from the supplied capture. It prevents the factory from guessing an ID, assuming that "free" means approved, or treating a multimodal input model as an image generator.

## OpenCode free model inventory

All prices in the capture are $0.00. The capture has two labeled price fields and two additional fields that are either $0.00 or a dash. The additional fields are recorded without inventing column names.

| Display name | Exact model ID | Input | Output | Additional fields |
|---|---|---|---|---|
| Beam | `beam-free` | $0.00 | $0.00 | third $0.00, fourth dash |
| Big Pickle | `big-pickle` | $0.00 | $0.00 | third $0.00, fourth $0.00 |
| DeepSeek V4.1 Flash | `deepseek-v4.1-flash-free` | $0.00 | $0.00 | third $0.00, fourth dash |
| Flint 40B | `flint-40b-free` | $0.00 | $0.00 | third $0.00, fourth dash |
| Hy4 flash | `hy4-flash-free` | $0.00 | $0.00 | third $0.00, fourth dash |
| Iceman | `iceman-free` | $0.00 | $0.00 | third $0.00, fourth dash |
| Inkling 2 Small | `inkling-2-small-free` | $0.00 | $0.00 | third $0.00, fourth $0.00 |
| Jev 1.13 | `jev-1.13-free` | $0.00 | $0.00 | third dash, fourth dash |
| LongCat 2.5 | `longcat-2.5-free` | $0.00 | $0.00 | third $0.00, fourth dash |
| MiMo-V2.6-Flash | `mimo-v2.6-flash-free` | $0.00 | $0.00 | third $0.00, fourth dash |
| Nemotron 3.5 Lightning | `nemotron-3.5-lightning-free` | $0.00 | $0.00 | third $0.00, fourth dash |
| Nemotron 3.5 Super VL | `nemotron-3.5-super-vl-free` | $0.00 | $0.00 | third $0.00, fourth dash |

## Capability notes

The supplied list contains no image-output model. It must not be used to generate illustrations, portraits, maps, or other raster book assets.

Some entries are multimodal input models. Nemotron 3.5 Super VL is a vision-language model that can inspect images and return text. Inkling 2 Small is also described in the companion OpenRouter capture as a multimodal input model. These are not image generators.

The remaining entries are treated as text or coding models. Their exact context limits, tool support, reasoning modes, and output limits are not established by this capture and must be checked from the live provider catalog before use.

The names Beam, Big Pickle, Flint 40B, Hy4 flash, Iceman, Jev 1.13, and LongCat 2.5 are preserved exactly. Their authors and licences are not stated in the supplied capture. Do not infer them.

## Entitlement and expiry checks

The "$0.00" price is not proof that the current account has a nonzero allowance. The following checks are mandatory before any test request:

1. Confirm the exact model ID is present in the live OpenCode catalog.
2. Confirm the current account has a nonzero free entitlement for that model.
3. Record the provider, model ID, request time, request type, result, and cost.
4. Record the licence and commercial-use terms for any generated output.
5. Record whether prompts or outputs may be retained or used for training.
6. Do not use a paid model if the free entitlement is zero.
7. Do not send restricted manuscript text, unpublished evidence, or personal data to a model with unknown retention terms.

Untested means NOT RUN. A listing is not a test.

## Relationship to the book pipeline

The 1858 lesson remains on the source-bound SVG path. The visual gate is not reopened by this register. No OpenCode model is admitted for authoring, review, or image generation.

The OpenRouter register is the companion record:

`work/factory/OPENROUTER-FREE-MODEL-REGISTER.md`

That register contains the only image-output candidate seen so far: Recraft V4.1 Flash V2 (free). It is not approved, its exact ID is unconfirmed, and its listing expires on 2026-11-28.

## Current decision

No OpenCode model is admitted to the production pipeline as of 2026-11-18.

No OpenCode model is approved for image generation, because the supplied list contains no image-output model.

The next permissible action is a read-only catalog check against a live OpenCode key, followed by one recorded low-cost test only if the account shows a nonzero free entitlement. No paid fallback is authorised.
