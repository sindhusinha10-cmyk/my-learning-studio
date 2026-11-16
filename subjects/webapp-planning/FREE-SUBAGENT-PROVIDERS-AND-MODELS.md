# Free Subagent Providers, Endpoints & Integration Guide

**Branch**: rena/f3417d95-mp  
**Purpose**: Central technical reference for Kilo, Cline, iCline, and Arena to deploy unlimited/daily renewing free subagents without paying for external tokens.  
**Key Storage Location**: :\Code by Akshat\pat\ (Do not commit raw secret keys into git).  
**Zero-Dash Status**: Certified clean (0 em-dashes, 0 en-dashes).

---

## 1. Integrated Provider Registry & Endpoints

| Provider | Base URL (OpenAI-Compatible) | Free Models Supported | Daily Quota / Limit | Source Key File |
| :--- | :--- | :--- | :--- | :--- |
| **Kilo AI Gateway** | https://ai-gateway.kilo.ai/api/v1 | kilo-auto/free | Unlimited free gateway routing | pat/kilo saradha.txt<br>pat/free model kilo.txt |
| **Cloudflare Workers AI** | https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1 | @cf/meta/llama-3.3-70b-instruct-fp8-fast<br>@cf/deepseek-ai/deepseek-r1-distill-qwen-32b<br>@cf/qwen/qwen2.5-72b-instruct | 10,000 Neurons/day free (resets daily 00:00 UTC) | pat/cloudfare api.txt<br>pat/free model maybe cloudfare.txt |
| **OpenRouter (Free Tier)** | https://openrouter.ai/api/v1 | deepseek/deepseek-r1:free<br>meta-llama/llama-3.3-70b-instruct:free<br>mistralai/mistral-small-24b-instruct:free | Rate-limited per min; permanent free daily quota | pat/openrouter saradha.txt |
| **ChinaAPI AI** | https://api.chinaapi.ai/v1 (or custom endpoint) | DeepSeek V3 / R1 Flash models | Free developer tier | pat/chinaapi ai.txt |
| **Numes AI** | https://api.numes.ai/v1 | Fast DeepSeek Flash models | Free developer tier | pat/numesai.txt |

---

## 2. Subagent Architecture Allocation

When spawning subagents for automated workflows, follow this division:

1. **Heavy Analytical / Audit Tasks** (e.g. TR-01 History source cross-check, CAD verification):
   - Model: deepseek/deepseek-r1:free (OpenRouter) or @cf/deepseek-ai/deepseek-r1-distill-qwen-32b (Cloudflare).
2. **Speed & Drafting Tasks** (e.g. Markdown styling, station card layout, zero-dash checks):
   - Model: @cf/meta/llama-3.3-70b-instruct-fp8-fast (Cloudflare) or kilo-auto/free (Kilo).
3. **Local Testing & Browser Validation**:
   - Executed locally via Cline using headless browser tools and test scripts.

---

## 3. How to Connect in Kilo and Cline

### In Kilo:
- Set active profile to **Custom OpenAI Endpoint** or **Kilo Auto Free**.
- To add Cloudflare: Set Base URL to https://api.cloudflare.com/client/v4/accounts/<ACCOUNT_ID>/ai/v1 and Bearer token from pat/cloudfare api.txt.

### In Cline / Roo Code:
- Provider: Select **OpenRouter** (enter key from pat/openrouter saradha.txt) or select **OpenAI Compatible** (enter Cloudflare or ChinaAPI endpoint).
- Subagent batch scripts can directly call these endpoints via standard Python 
equests or urllib without third-party frameworks.
