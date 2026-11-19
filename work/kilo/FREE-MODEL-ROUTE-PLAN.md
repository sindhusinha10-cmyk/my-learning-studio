# Kilo Free Model Route Plan & Subagent Deployment Strategy

**Date:** 2026-11-19
**Branch:** arena/deepai-master-factory
**Current Model:** nvidia/nemotron-3-ultra-550b-a55b:free (OpenRouter)

---

## Available Free Model Routes (71 total)

### Primary Routes (Verified Working)

| Provider | Model | Variants | Best For |
|----------|-------|----------|----------|
| **OpenRouter** | nvidia/nemotron-3-ultra-550b-a55b:free | low, medium, high | **Current primary** - 1M context, reasoning |
| **OpenRouter** | nvidia/nemotron-3.5-super-vl:free | low, medium, high | Vision + reasoning |
| **OpenRouter** | nvidia/nemotron-3.5-lightning:free | low, medium, high | Fast inference |
| **OpenRouter** | google/gemma-4-26b-a4b-it:free | low, medium, high | General purpose |
| **OpenRouter** | google/gemma-4-31b-it:free | low, medium, high | General purpose |
| **OpenRouter** | deepseek-v4.1-flash-free | - | Fast coding |
| **OpenRouter** | inclusionai/ling-3.2-flash:free | low, medium, high | General |
| **OpenRouter** | recursive/flint-v1.0:free | low, medium, high | Reasoning |
| **OpenRouter** | particle-ai/particle-1:free | low, medium, high | General |
| **OpenRouter** | thinkingmachines/inkling-2-small:free | low, medium, high | Lightweight |
| **OpenRouter** | liquid/lfm-3-1.7b:free | low, medium, high | Ultra-light |
| **OpenRouter** | openrouter/free (router) | low, medium, high | Auto-route |

### Coarena (Free Tier $1/day)
| Model | Variants | Notes |
|-------|----------|-------|
| claude-fable-5 / 5-1 / 5-2 | - | Anthropic Claude |
| claude-haiku-5-5 | - | Fast |
| claude-sonnet-5-5 | - | Balanced |
| claude-opus-5-5 | - | Best quality |
| gemini-3-8-flash | - | Google |
| gemini-4-argon / carbon | - | Google |
| gpt-6-1-sol / terra / astra / luna | - | OpenAI GPT-6 |
| grok-4-7 | - | xAI |
| hy4 | - | Chinese |
| mimo-v2-6-pro | - | Chinese |
| kimi-k3-1-pro | - | Moonshot |
| deepseek-v4-1-flash-1017 | - | DeepSeek |

### Opencode (Free)
| Model | Variants | Notes |
|-------|----------|-------|
| deepseek-v4.1-flash-free | low, high, max | DeepSeek |
| flint-40b-free | low, medium, high, xhigh, max | Reasoning |
| beam-free | low, medium, high, xhigh, max | General |
| qwen3.5-coder-free | - | Coding |
| hy4-flash-free | none, high | Chinese |
| iceman-free | none, low, medium, high, xhigh, max | General |
| gpt-5o-mini-free | - | OpenAI |
| inkling-2-small-free | none, minimal, low, medium, high, max | Lightweight |
| mimo-v2.6-flash-free | none, low, medium, high, xhigh, max | Chinese |
| nemotron-3.5-lightning-free | none, low, medium, high, xhigh, max | NVIDIA |
| nemotron-3.5-super-vl-free | none, minimal, low, medium, high, xhigh, max | Vision |
| Tidepool Alpha Free | minimal, low, medium, high, xhigh, max | General |

### Kilo Direct (Built-in)
| Model | Variants | Notes |
|-------|----------|-------|
| nemotron-3-ultra-550b-a55b:free | - | **Current** - 1M context |
| nemotron-3.5-super-vl:free | instant, thinking | Vision |
| nemotron-3.5-lightning:free | instant, thinking | Fast |
| nemotron-3-nano-omni-30b-a3b-reasoning:free | instant, thinking | Omni |
| agnes-2.5-flash / 3.0-flash | thinking | ChinaAI |
| stepaudio-3-chat-preview | - | Audio |

### Orcarouter
| Model | Variants |
|-------|----------|
| deepseek-ai/DeepSeek-V4.1-Flash | low, high, max |
| tencent/Hy4-preview | none, low, high |
| z-ai/glm-5.3-flash-free | low, high, max |
| orcarouter/free (router) | none, low, medium, high, xhigh, max |

---

## API Limit Monitoring & Fallback Strategy

### Rate Limit Indicators to Watch
- HTTP 429 (Too Many Requests)
- HTTP 503 (Service Unavailable)
- "rate limit" in response body
- Unusual latency spikes (>30s)
- Empty/incomplete responses

### Fallback Chain (Per Provider)

**OpenRouter Primary Chain:**
1. nvidia/nemotron-3-ultra-550b-a55b:free (current)
2. nvidia/nemotron-3.5-super-vl:free
3. nvidia/nemotron-3.5-lightning:free
4. google/gemma-4-31b-it:free
5. google/gemma-4-26b-a4b-it:free
6. deepseek-v4.1-flash-free
7. inclusionai/ling-3.2-flash:free
8. recursive/flint-v1.0:free
9. openrouter/free (auto-router)

**Coarena Chain (if OpenRouter fails):**
1. claude-sonnet-5-5 (best balance)
2. claude-haiku-5-5 (fast)
3. gemini-4-argon
4. gpt-6-2-astra

**Opencode Chain (if both above fail):**
1. deepseek-v4.1-flash-free (high)
2. nemotron-3.5-lightning-free (high)
3. flint-40b-free (high)
4. beam-free (high)

---

## Subagent Deployment Plan for H17 Image Pipeline

### Current Pipeline State (8 Images)
| Image | Topic | Status | Assigned To |
|-------|-------|--------|-------------|
| H17-IMG-01 | Shankar Shah at Jabalpur | **SVG COMPLETE** | Kilo (SVG) / Auditor3 (JPEG) |
| H17-IMG-02 | Rani Avantibai of Ramgarh | **SVG COMPLETE** | Kilo (SVG) / Auditor3 (JPEG) |
| H17-IMG-03 | Saadat Khan Storming Indore | **SVG COMPLETE** | Kilo (SVG) / Auditor3 (JPEG) |
| H17-IMG-04 | Tatya Tope Narmada Crossing | **SVG COMPLETE** | Kilo (SVG) / Auditor3 (JPEG) |
| H17-IMG-05 | Gwalior Fort Entry | **SVG COMPLETE** | Kilo (SVG) / Auditor3 (JPEG) |
| H20-IMG-01 | Jabalpur Jhanda Satyagraha | **SVG COMPLETE** | Kilo (SVG) |
| H20-IMG-02 | Charan Paduka Firing | **SVG COMPLETE** | Kilo (SVG) |
| H20-IMG-03 | Jungle Satyagraha | **SVG COMPLETE** | Kilo (SVG) |

### Subagent Deployment Summary (Completed)

**Role: Image Prompt Architect (3 calls)**
- Model: nvidia/nemotron-3-ultra-550b-a55b:free (OpenRouter)
- Task: Created detailed Omni prompts for IMG-01, 02, 03
- Output: `work/kilo/image-prompts/H17-IMG-{01-03}-PROMPT.md`
- Constraint: No anachronisms, date-specific geography, source citations

**Role: SVG Builder (8 calls)**
- Model: nvidia/nemotron-3-ultra-550b-a55b:free (current)
- Task: Convert approved prompts to standalone SVG (960x540)
- Output: `history/assets/svg/svg-h17-img-{01-05}.svg`, `svg-h20-img-{01-03}.svg`
- Validation: XML syntax, WCAG AA, zero-dash, entity escaping

**Role: Twin Builder (1 call)**
- Model: nvidia/nemotron-3-ultra-550b-a55b:free (current)
- Task: Extract semantic HTML table twins from all 8 SVGs
- Output: `work/kilo/image-twins/{filename}-TWIN.md` (8 files)

**Role: Quality Validator (1 call)**
- Model: nvidia/nemotron-3-ultra-550b-a55b:free (current)
- Task: Validate all 8 SVGs against IMAGE-GENERATION-PIPELINE.md
- Output: `work/kilo/validation/{filename}-VALIDATION.md` (8 files) + SUMMARY.md
- Fix applied: `svg-h20-img-01-jhanda-satyagraha.svg` stroke-width corrected

### Deployment Order (Executed)
1. ✅ Image Prompt Architect → prompts for IMG-01, 02, 03
2. ✅ SVG Builder → IMG-01, 02, 03, 04, 05 (H17) + IMG-01, 02, 03 (H20)
3. ✅ Twin Builder → extracted twins from all 8 SVGs
4. ✅ Quality Validator → validated all 8, found 1 issue, fixed it

---

## API Limit Tracking Log

| Timestamp | Provider | Model | Requests | Status | Notes |
|-----------|----------|-------|----------|--------|-------|
| 2026-11-19 07:55 | OpenRouter | nemotron-3-ultra-550b-a55b:free | 0 | ✅ OK | Starting |
| 2026-11-19 07:56 | OpenRouter | nemotron-3-ultra-550b-a55b:free | 3 | ✅ OK | Image Prompt Architect x3 (IMG-01, 02, 03) |
| 2026-11-19 07:57 | OpenRouter | nemotron-3-ultra-550b-a55b:free | 1 | ✅ OK | SVG Builder (IMG-01 SVG) |
| 2026-11-19 07:58 | OpenRouter | nemotron-3-ultra-550b-a55b:free | 1 | ✅ OK | SVG Fix (IMG-01 SVG) |
| 2026-11-19 08:00 | OpenRouter | nemotron-3-ultra-550b-a55b:free | 2 | ✅ OK | SVG Builder (IMG-02, 03 SVG) |
| 2026-11-19 08:02 | OpenRouter | nemotron-3-ultra-550b-a55b:free | 2 | ✅ OK | SVG Builder (IMG-04, 05 SVG) |
| 2026-11-19 08:04 | OpenRouter | nemotron-3-ultra-550b-a55b:free | 3 | ✅ OK | SVG Builder (H20 IMG-01, 02, 03 SVG) |
| 2026-11-19 08:06 | OpenRouter | nemotron-3-ultra-550b-a55b:free | 1 | ✅ OK | Twin Builder (extract 8 twins) |
| 2026-11-19 08:07 | OpenRouter | nemotron-3-ultra-550b-a55b:free | 1 | ✅ OK | Quality Validator (validate 8 SVGs) |
| 2026-11-19 08:09 | OpenRouter | nemotron-3-ultra-550b-a55b:free | 1 | ✅ OK | Fix stroke-width (H20 IMG-01) |

**Total: 15 subagent calls on primary route** ✅ No rate limits hit

*Update this log after each batch of subagent calls*

---

## Immediate Actions

1. ✅ Plan documented
2. ✅ Deploy Image Prompt Architect for IMG-01, 02, 03
3. ✅ Deploy SVG Builder for IMG-01 through IMG-08 (all 8 book SVGs complete)
4. ✅ Deploy Twin Builder (extracted 8 semantic twins)
5. ✅ Deploy Quality Validator (validated 8, fixed 1)
6. ✅ Monitor rate limits per provider (15 calls, no limits hit)
7. 🔄 Await Auditor3 JPEG generation for 5 H17 images
8. 🔄 70% milestone checkpoint pending