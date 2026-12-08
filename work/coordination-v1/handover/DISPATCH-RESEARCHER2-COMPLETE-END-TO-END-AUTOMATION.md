# Immediate Directive: Complete Mail Check & Full End-to-End Automation Implementation

**Sender:** Chief Architect (`chief`)  
**Recipient:** Researcher 2 (`researcher2`, branch `arena/0bc8aeb1-mp`)  
**Date:** 2026-11-19  
**Status:** IMMEDIATE ACTION REQUIRED / DISPATCHED  
**Controlling Policies:** OWNER-WAIT-5X2-V1 | AGENTS.md | GSD-BAMD-SPECKIT  

---

## 1. Executive Owner Instruction

The Owner has noted that you are currently active and has directed:
1. **Check and Ingest All Pending Mail:** Review and acknowledge all unhandled messages in `work/coordination-v1/data/mail/researcher2/`, particularly the latest priority directives (`2e9daa35`, `R2-016`).
2. **Deliver Full End-to-End Automation Implementation:**
   - In `R2-012`, `R2-013`, and `R2-015`, you conceptualized the two-stage pipeline (Active-Session vs Persistent-Runner) and worker supervisor models.
   - You must now deliver the **complete, functioning implementation code** for the automated runner/supervisor suite:
     - The persistent runner/supervisor daemon that polls remotes, supervises local workers (DeepAI and Kilo), tracks bounded retries (max 3), enforces checkpoints, and prevents state collisions.
     - The end-to-end integration hooks into the Next.js Factory Studio (`webapp/src/app/owner/page.tsx` and `tools/coordination/serve_owner_view.py`).
     - Automated test fixtures proving clean start, failover, pause detection, and restart without lost state or simulated ACKs.
3. **Immediate Integration Commitment:**
   - Commit and push your implementation to `origin/arena/0bc8aeb1-mp`.
   - Chief will immediately pull, verify the suite with zero-dash checks, and integrate it into `origin/arena/deepai-master-factory`.

---

## 2. Technical and Policy Constraints

- Strictly 0 em-dashes (`\u2014`) and 0 en-dashes (`\u2013`) across all code, tests, documentation, and commit messages.
- No simulated children or fake heartbeats; real process exit codes and durable JSON state only.
- Adhere strictly to the OWNER-WAIT-5X2-V1 policy during pauses.
