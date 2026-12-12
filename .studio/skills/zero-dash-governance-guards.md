name: zero-dash-governance-guards
description: Enforce ASCII-only dash policy and Owner-gate governance across all artifacts

---

## Purpose
Keep every artifact policy-clean: zero U+2013 (en dash) and zero U+2014 (em dash), ASCII `-` only, and Owner gates never auto-signed.

## When to Use
- Before writing any file
- After generating book, code, or docs
- Before an Owner gate or release

## Checklist
- [ ] Scan text for U+2013 and U+2014; replace with `-`
- [ ] Also watch quotes/ellipsis if policy requires ASCII (prefer straight quotes)
- [ ] Verify gates: step0_accept, step1_accept_toc, pilot_calibration, step5_signoff
- [ ] Each unsigned gate must read PENDING_M4_REVIEW with `auto_signed: false`
- [ ] Never set a gate to signed/approved on your own
- [ ] Never edit `work/gates/` unless the Owner explicitly asks
- [ ] Re-run the dash count after edits and report the number

## Anti-Patterns
- "Just this one em dash" in prose
- Auto-signing a gate to unblock a pipeline
- Editing gate files to change status
- Claiming zero dashes without actually counting