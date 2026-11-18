# MODEL RUN: QA and Regression Lead, fixture rerun R1

Date: 2026-11-18 (IST)
Parent task: `factory-subarch-coverage-20261118-d1`
Execution class: `EXTERNAL_MODEL_RUN` (free route; the DeepAI child dispatch for this packet stayed `UNSENT_PROVIDER_LIMIT`)
Provider: Cloudflare Workers AI
Model: `@cf/meta/llama-3.3-70b-instruct-fp8-fast`
HTTP status: 200
Provider response id: `chatcmpl-ee941eb5-e7f9-4807-a834-3ca21a8f3d5b`
Prompt SHA-256 (first 16): `72ff8208630d49d1`
Dash sanitization: 0 em, 0 en replaced with ASCII hyphens
Note: all numeric evidence below was computed locally by this thread before the call; the model only reorganized and interpreted it. This report is an observation, not an approval.

---

# Fixture Rerun and Adversarial Analysis R1
The original run has 7 findings in 6 classes. 
A1: FIRED - proves the checker fires on visuals outside figures.
A2: NOT FIRED - proves the checker correctly handles reversed twin class order.
A3: FIRED - proves the checker fires on empty claims ledgers.
A4: NOT FIRED - proves the checker has weak review matching.
DEFECTS-TO-DESIGNER list: 
- WEAK REVIEW MATCHING