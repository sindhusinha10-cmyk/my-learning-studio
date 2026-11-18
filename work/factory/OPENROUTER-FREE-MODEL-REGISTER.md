# OpenRouter Free Model Register

Status: OBSERVED SNAPSHOT, NOT AN APPROVAL
Captured: 2026-11-18 (IST)
Last status update: 2026-11-18 13:21 IST
Source: user-provided OpenRouter model listing capture
Verification: no OpenRouter API call was made. Model IDs, quotas, licences, retention terms, and availability are UNCONFIRMED.

Companion register: work/factory/OPENCODE-FREE-MODEL-REGISTER.md

## Why this record exists

This register preserves the free-model surface visible in the supplied OpenRouter listing so the factory can evaluate a separate free lane without relying on memory or assuming that a displayed listing is an approved production dependency.

A zero price at capture is not a rights clearance, a data-protection approval, a quality guarantee, or a stable quota. Every model below remains UN admitted until its exact model ID, account entitlement, licence, and output rights are checked.

## Image generation finding

The capture lists exactly one image-output model:

| Display name | Author | Price at capture | Expiry note | Capability notes |
|---|---|---|---|---|
| Recraft V4.1 Flash V2 (free) | Recraft | $0 per M input and output tokens | Going away November 28, 2026 | Text-to-image only. Image inputs, styles, and style references are not supported. Supports image_config values rgb_colors and background_rgb_color. |

Exact model ID: UNCONFIRMED. Resolve it from the live OpenRouter models endpoint before any request.

Reference supplied in the listing:

https://openrouter.ai/docs/features/multimodal/image-generation

### What this does and does not solve

It does not solve the Gemini image quota problem. A Gemini key with a 0/0 image limit remains unusable. OpenRouter is a separate provider and requires its own key, entitlement, and quota.

It is also not a stable production dependency. The listing says the model is going away on 2026-11-28, which is ten days after this capture.

For the 1858 lesson, this model cannot replace the source-bound SVG matrix. It must not be used to invent historical scenes, portraits, uniforms, maps, or treaty text. A generated image would reopen the A3 and G13 visual gates rather than close them.

## Important terminology correction

The OpenRouter listing includes models with "Omni" in the name, such as NVIDIA Nemotron 3 Nano Omni. Those are multimodal input models. They accept text, image, video, or audio and return text. They do not generate images.

In this capture, Recraft V4.1 Flash V2 is the only image generator. Omni is not an image-generation fallback.

## Free text and multimodal models

The listing reports 14 text models. These are the entries visible in the supplied capture. Descriptions are compressed and are not approvals.

| Display name | Author | Context | Notes |
|---|---|---|---|
| Ling 3.2 Flash (free) | inclusionAI | 1.05M | Text and image input, up to 200 images per request, thinking can be disabled |
| ERNIE-5.5-Flash-Preview (free) | Baidu | 1.02M | Coding, agentic work, long context |
| Inkling 2 Small (free) | Thinking Machines | 1.05M | Multimodal input, 17B active of 594B total, expires November 19, 2026 |
| LFM3-1.7B (free) | LiquidAI | 262K | Small agentic model, prompts and outputs may be retained and used for training |
| Particle-1 (free) | Particle AI | 1.05M | Agentic coding, token-efficient |
| Flint (free) | Recursive | 262K | Coding agent model |
| Nemotron 3.5 Super VL (free) | NVIDIA | 1M | Text, image, document, screenshot, and video input, text output |
| Dots3-Note Preview (free) | Dots Studio | 512K | Reasoning, coding, multimodal, long context, expires December 31, 2026 |
| Nemotron 3.5 Lightning (free) | NVIDIA | 1M | High-throughput agentic work |
| North Mini Code (free) | Cohere | 256K | Coding agent model, Apache 2.0, up to 64K output |
| Nemotron 3 Ultra (free) | NVIDIA | 1M | Frontier reasoning and orchestration |
| Nemotron 3 Nano Omni (free) | NVIDIA | 256K | Text, image, video, and audio input, text output |
| Gemma 4 26B A4B (free) | Google | 262K | Text, image, and video input, Apache 2.0 |
| Gemma 4 31B (free) | Google | 262K | Text and image input, Apache 2.0 |

Counts from the listing: Text 14, Image 1, Video 0, Speech 2, Decisions 4, Embeddings 3, Rerank 1, More 1.

## Decision and classification models

| Display name | Author | Notes |
|---|---|---|
| Decider Flash V1.3 (free) | Perplexity | Typed probabilistic answers, classification, routing, moderation, rubric scoring |
| Decider V1.3 (free) | Perplexity | Larger sibling of Decider Flash, same contract, adds locate on the Extractions route |
| Span-01 Lite | Respan | Behavior scoring, returns probability that a behavior is present in a conversation span |
| Span-01 Lite (free) | Respan | Lighter free tier of Span-01 Lite, same behavior-scoring purpose |

The capture shows two entries with the Span-01 Lite display name at different usage figures. Treat them as separate listings until the live model IDs are resolved.

## Embedding and rerank models

| Display name | Author | Notes |
|---|---|---|
| Nemotron 3.5 Embed 1B (free) | NVIDIA | Multimodal retrieval embedding, 2048 dimensions, truncatable |
| Nemotron 3.5 Embed 8B (free) | NVIDIA | Multimodal retrieval embedding, 4096 dimensions, truncatable |
| Nemotron 3.5 Rerank 8B (free) | NVIDIA | Reranking |
| Nemotron 3 Embed 1B (free) | NVIDIA | Text embedding, smaller footprint |

## Speech models

| Display name | Author | Notes |
|---|---|---|
| HeyGen Voice Turbo (free) | HeyGen | Text-to-speech, 10 default voices, 44.1 kHz mono PCM, 39 languages, 5,000 characters per request, expires November 30, 2026 |
| Fish Audio S2.1 Pro Free | Fish Audio | No-cost testing and low-volume use, no production latency or availability guarantee |

Speech models are outside the current Book Only visual scope. They are recorded for completeness and are not approved for this chapter.

## Expiring listings

These expiry notes are from the capture and must be rechecked before use:

| Model | Expiry note |
|---|---|
| Inkling 2 Small (free) | November 19, 2026 |
| Recraft V4.1 Flash V2 (free) | November 28, 2026 |
| HeyGen Voice Turbo (free) | November 30, 2026 |
| Dots3-Note Preview (free) | December 31, 2026 |

## Admission rules for this factory

1. Resolve the exact model ID from the live provider catalog. Do not infer an ID from a display name.
2. Confirm the account actually has a nonzero free entitlement for that model.
3. Record the licence, commercial-use terms, and data-retention terms.
4. Do not send restricted manuscript text, unpublished evidence, or personal data to a free model whose retention terms are unknown.
5. Do not use generated historical imagery as evidence. Source-bound SVG, cited maps, and properly licensed archival images remain the only acceptable historical visuals.
6. Do not use a paid fallback if the free entitlement is zero.
7. Keep a per-model test record with timestamp, request type, result, and cost. Untested stays NOT RUN.

## Current decision

No OpenRouter model is admitted to the production pipeline by this register.

Recraft V4.1 Flash V2 is the only candidate for raster generation, and only after a live entitlement check, licence review, and an explicit visual-gate exception. The 1858 lesson remains on the SVG path.

Gemini image generation remains unavailable under the observed 0/0 quota. This register does not change that finding.
