# Operational Directive for Auditor 3 (Visual Assets & Compliance Auditor)

**Identity:** `auditor3`
**Inbox:** `work/coordination-v1/data/mail/auditor3/`
**Target Work:** Compliance Deviation Remediation (Story US-02) and H17 SVG Asset Creation (IMG-H17-01)
**Standards:** Strictly 0 em-dashes and 0 en-dashes; pure Python only; semantic SVG only.

---

### Step 1: Acknowledge Pending Coordination Mails
Acknowledge priority task assignment and compliance audit directives:

```bash
python tools/coordination/coordination.py --actor auditor3 ack 01e0f277b06b4d348a8ebc22d4f29108 --evidence "work/reports/FLEET-COMPLIANCE-SWEEP-20261119.md"
python tools/coordination/coordination.py --actor auditor3 ack 063cea5112bc443bb674cfb15998a44b --evidence "work/reports/AUDITOR3-LISTENER-REPORT.md"
```

---

### Step 2: Remediate Story US-02 Compliance Deviations
Inspect `work/backlog/USER-STORIES-BUCKET.md` under story `US-02`:
- Review the six compliance deviation items identified by Researcher 2.
- Verify zero forbidden `.phase-*` robotic CSS classes exist in published chapters.
- Check that all HTML files conform to pure semantic typography.

Submit report:
```bash
python tools/coordination/coordination.py --actor auditor3 state US-02 --state RESULT_SUBMITTED --evidence "work/reports/FLEET-COMPLIANCE-SWEEP-20261119.md"
```

---

### Step 3: Produce Clean SVG for Chapter H17 (IMG-H17-01)
Review the approved image brief: `work/backlog/image-pool/IMG-H17-01.md`.
Generate or finalize: `history/assets/svg/svg-h17-revolt-centers.svg`.

Ensure:
- Valid SVG XML structure with viewBox and semantic labels.
- Zero U+2014 or U+2013 characters.
- Text representation provided for non-visual and print proofing.

---

### Step 4: Run Coordination Desk Server
Ensure your background coordination listener is active:

```bash
python work/researcher-2/auditor3-coordination/server.py --port 8765
```
