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
| H17-IMG-02 | Rani Avantibai of Ramgarh | PROMPT READY | Image Prompt Architect |
| H17-IMG-03 | Saadat Khan Storming Indore | PROMPT READY | Image Prompt Architect |
| H17-IMG-04 | Tatya Tope Narmada Crossing | PENDING | - |
| H17-IMG-05 | Gwalior Fort Entry | PENDING | - |
| H20-IMG-01 | Jabalpur Jhanda Satyagraha | PENDING | - |
| H20-IMG-02 | Charan Paduka Firing | PENDING | - |
| H20-IMG-03 | Jungle Satyagraha | PENDING | - |

### Subagent Deployment Strategy

**Role: Image Prompt Architect (1)**
- Model: nvidia/nemotron-3.5-super-vl:free (OpenRouter) - vision capable
- Task: Create detailed, historically accurate Omni prompts for each image
- Output: `work/kilo/image-prompts/H17-IMG-{01-08}-PROMPT.md`
- Constraint: No anachronisms, date-specific geography, source citations

**Role: SVG Builder (1)**
- Model: nvidia/nemotron-3-ultra-550b-a55b:free (current)
- Task: Convert approved prompts to standalone SVG (960x540)
- Output: `history/assets/svg/svg-h17-img-{01-08}.svg`
- Validation: XML syntax, WCAG AA, zero-dash, entity escaping

**Role: Twin Builder (1)**
- Model: google/gemma-4-31b-it:free (OpenRouter) - fast
- Task: Create semantic HTML table twins for each SVG
- Output: Embedded in SVG as comment + `work/kilo/image-twins/H17-IMG-{01-08}-TWIN.md`

**Role: Quality Validator (1)**
- Model: deepseek-v4.1-flash-free (Opencode) - fast coding
- Task: Validate XML, zero-dash, WCAG AA, entity escaping
- Output: `work/kilo/validation/H17-IMG-{01-08}-VALIDATION.md`

### Deployment Order
1. **First**: Image Prompt Architect creates prompts for IMG-01, 02, 03
2. **Then**: SVG Builder creates SVGs for approved prompts
3. **Parallel**: Twin Builder + Validator on completed SVGs
4. **Loop**: As each image completes, deploy next in pipeline

---

## API Limit Tracking Log

| Timestamp | Provider | Model | Requests | Status | Notes |
|-----------|----------|-------|----------|--------|-------|
| 2026-11-19 07:55 | OpenRouter | nemotron-3-ultra-550b-a55b:free | 0 | ✅ OK | Starting |
| 2026-11-19 07:56 | OpenRouter | nemotron-3-ultra-550b-a55b:free | 3 | ✅ OK | Image Prompt Architect x3 (IMG-01, 02, 03) |
| 2026-11-19 07:57 | OpenRouter | nemotron-3-ultra-550b-a55b:free | 1 | ✅ OK | SVG Builder (IMG-01 SVG) |
| 2026-11-19 07:58 | OpenRouter | nemotron-3-ultra-550b-a55b:free | 1 | ✅ OK | SVG Fix (IMG-01 SVG) |

*Update this log after each batch of subagent calls*

---

## Immediate Actions

1. ✅ Plan documented
2. 🔄 Deploy Image Prompt Architect for IMG-01, 02, 03
3. ⏳ Wait for Auditor3 IMG-01 completion signal
4. ⏳ Deploy SVG Builder for approved prompts
5. ⏳ Monitor rate limits per provider