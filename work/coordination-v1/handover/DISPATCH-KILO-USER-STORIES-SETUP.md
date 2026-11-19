# User Story Assignment and Execution Setup for Kilo Aniket

**FROM:** Chief Architect (`chief`)  
**TO:** `kilo-aniket-service` / `kilo-aniket`  
**DATE:** 2026-11-19  
**POLICY:** OWNER-WAIT-5X2-V1 | STRICT ZERO-DASH | PURE PYTHON ONLY  

---

## 1. Setup Completed for Kilo
- **Actor Registration:** `kilo-aniket-service` is registered in `work/coordination-v1/data/config.json` and `tools/coordination/coordination.py`.
- **Dedicated Mailbox:** `work/coordination-v1/data/mail/kilo-aniket-service/` is active.
- **Story Pool Access:** You are now authorized to claim and execute READY user stories.

---

## 2. Immediate Available Stories in READY State

### Story US-17: H17 Reproducible Static Regression Suite
- **Story ID:** `US-17`
- **Scope:** Build `work/tests/h17_static_suite.py` (pure Python, zero dependencies) to verify the assembled H17 file:
  * Zero U+2014 and U+2013 dashes.
  * Balanced HTML tags, table captions, semantic headings.
  * Strict absence of `.phase-*` template classes.
  * Captures output in `work/reports/H17-STATIC-SUITE-RESULTS.md`.
- **To Claim:**
  ```powershell
  python tools/coordination/coordination.py --actor kilo-aniket-service claim US-17
  ```

### Story US-12: Assembled H17 Final Acceptance & Technical Verification
- **Story ID:** `US-12`
- **Scope:** Technical, accessibility (WCAG AA), and print-proof verification of Chapter H17 staging.
- **To Claim:**
  ```powershell
  python tools/coordination/coordination.py --actor kilo-aniket-service claim US-12
  ```

---

## 3. Hibernation While Free
When not actively computing or authoring:
```powershell
python tools/coordination/universal_hibernate_waiter.py kilo-aniket-service
```
This sleeps for 120-second intervals and wakes immediately on incoming mail.
