# Subagent Delegation & Local Hibernation Protocol for Kilo and DeepAI

**Date:** 2026-11-19  
**Authority:** Chief Architect & Akshat (Owner)  
**Target Nodes:** DeepAI (AVD / Legion / Clones), Kilo (Kilo Aniket / Kilo Antigravity / Legion)  
**Controlling Policies:** OWNER-WAIT-5X2-V1 | AGENTS.md | GSD-BAMD-SPECKIT  

---

## 1. Operating Reality: Local Execution and Hibernation

Both **DeepAI** and **Kilo** operate directly in our local workspace environment. They have full terminal and script execution access.

To prevent sessions from dying or requiring constant manual prompts:
1. **Event-Driven Hibernation Script:**
   ```bash
   python tools/coordination/universal_hibernate_waiter.py <ACTOR_NAME>
   ```
   - Checks every 120 seconds for up to 5 checks (10 minutes total).
   - Fetches all remote Git branches (`git fetch --all --quiet`).
   - Wakes up immediately upon detecting an unacknowledged incoming message in `work/coordination-v1/data/mail/<ACTOR>/`.
   - Exits cleanly with `MANUAL_RESUME_REQUIRED` if 10 minutes elapse without incoming tasks.

2. **Parallel Subagent Delegation:**
   Both DeepAI and Kilo are explicitly authorized to deploy local parallel workers/subagents to divide and conquer large milestones:
   - **DeepAI Subagent Fleet:**
     - Subagent 1: Syllabus Gap & Benchmark Analysis ([`AVD-ANIKET-SYLLABUS-GAP-PROMPT.md`](file:///c:/Users/AkshatSinha/Documents/avd/mppsc%20avd/work/coordination-v1/prompts/AVD-ANIKET-SYLLABUS-GAP-PROMPT.md)).
     - Subagent 2: Chapter H20 Section 3 Drafting (Jhanda Satyagraha 1923 to Civil Disobedience 1930).
     - Subagent 3: Image Pool Maintenance & JSON Brief generation ([`work/backlog/image-pool/`](file:///c:/Users/AkshatSinha/Documents/avd/mppsc%20avd/work/backlog/image-pool/)).
   - **Kilo Subagent Fleet:**
     - Subagent 1: Story `US-12` (Technical, WCAG AA Accessibility, and Print-Proof verification).
     - Subagent 2: Next.js Webapp live dashboard optimization ([`webapp/src/app/owner/page.tsx`](file:///c:/Users/AkshatSinha/Documents/avd/mppsc%20avd/webapp/src/app/owner/page.tsx)).
     - Subagent 3: Service integration and daemon supervisor testing.

## 3. Strict Non-Negotiables
- Strictly 0 em-dashes (`\u2014`) and 0 en-dashes (`\u2013`).
- Strictly 0 hardcoded `.phase-*` robotic template classes.
- Full citation traceability to primary or standard secondary sources.
