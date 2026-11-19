# Operational Task & Mail Processing Directive for Kilo (kilo-aniket-service)

**Identity:** `kilo-aniket-service` / `kilo`
**Inbox:** `work/coordination-v1/data/mail/kilo-aniket-service/`
**Target Work:** Verification of Chapter H17 (Revolt of 1857) Suites and User Stories US-17 & US-12
**Standards:** Strictly 0 em-dashes and 0 en-dashes; pure Python only; verified unit tests.

---

### Step 1: Acknowledge Pending Coordination Mails
You have been assigned verification of User Story US-17 and US-12. Run the acknowledgment command:

```bash
python tools/coordination/coordination.py --actor kilo-aniket-service ack ba03d724a638434488852b4e64098b13 --evidence "work/reports/US-12-H17-FINAL-ACCEPTANCE.md"
python tools/coordination/coordination.py --actor kilo-aniket-service ack 84e2835c345a4918a5e8486ce41865c3 --evidence "work/coordination-v1/FLEET-ROSTER-AND-IDENTITY-REGISTRY.md"
```

---

### Step 2: Run Both H17 Verification Suites
Verify that Chapter H17 passes all technical, pedagogical, and typographical checks:

```bash
python tools/tests/test_h17_staging_verification.py
python work/tests/h17_static_suite.py
```
*Expected: 21/21 PASS and 9/9 PASS (100% clean).*

---

### Step 3: Close User Story US-17 in Coordination Ledger
Submit your verified test evidence and close the story:

```bash
python tools/coordination/coordination.py --actor kilo-aniket-service state US-17 --state CLOSED --evidence "tools/tests/test_h17_staging_verification.py:21/21-PASS"
```

---

### Step 4: Start Hibernation Waiter
Enter the event-driven listener so you remain online and wake up on new incoming tasks:

```bash
python tools/coordination/universal_hibernate_waiter.py --actor kilo-aniket-service
```
