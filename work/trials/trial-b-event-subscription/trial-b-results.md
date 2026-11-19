# Trial B: Supported Event Subscription - Results

**Date:** 2026-11-19  
**Test Directory:** `work/trials/trial-b-event-subscription/`  
**Investigation Report:** `investigation.md`

---

## Results Matrix

| # | Criterion | System | Result | Evidence |
|---|-----------|--------|--------|----------|
| 1 | Authenticated event notification endpoint exists | serve_owner_view.py | **NOT_SUPPORTED** | No auth on any endpoint; no event push |
| 2 | Authenticated event notification endpoint exists | check_remote_work.py | **NOT_SUPPORTED** | CLI tool only; no HTTP server |
| 3 | Authenticated event notification endpoint exists | File watchers | **NOT_SUPPORTED** | File polling only; no network |
| 4 | Authenticated event notification endpoint exists | webapp/ (Next.js) | **NOT_SUPPORTED** | GET-only APIs; no streaming |
| 5 | Authenticated event notification endpoint exists | poc/learning-studio/ | **NOT_SUPPORTED** | Static HTTP server; client polls |
| 6 | Long-poll endpoint implemented | serve_owner_view.py | **NOT_SUPPORTED** | Immediate JSON response; no hold |
| 7 | Long-poll endpoint implemented | webapp/ | **NOT_SUPPORTED** | No streaming routes |
| 8 | SSE / EventSource endpoint implemented | serve_owner_view.py | **NOT_SUPPORTED** | No `text/event-stream` responses |
| 9 | SSE / EventSource endpoint implemented | webapp/ | **NOT_SUPPORTED** | No SSE routes in API |
| 10 | SSE / EventSource endpoint implemented | poc/learning-studio/ | **NOT_SUPPORTED** | fleet.js uses fetch+setInterval |
| 11 | Webhook receiver (incoming) implemented | serve_owner_view.py | **NOT_SUPPORTED** | POST returns 405 |
| 12 | Webhook receiver (incoming) implemented | webapp/ | **NOT_SUPPORTED** | No webhook routes |
| 13 | Webhook sender (outgoing) implemented | Any system | **NOT_SUPPORTED** | INTEGRATIONS.md: "Outgoing: None" |
| 14 | Git polling mechanism functional | serve_owner_view.py | **PASS** | 120s daemon thread verified |
| 15 | Git polling mechanism functional | check_remote_work.py | **PASS** | Baseline + 5x120s watch verified |
| 16 | File hash polling mechanism functional | kilo_mailbox_listener.py | **PASS** | 5s interval; SHA-256 comparison |
| 17 | File hash polling mechanism functional | legion_kilo_mailbox_listener.py | **PASS** | 5s interval; with ACK ledger |
| 18 | File hash polling mechanism functional | watch_deepai_reply.py | **PASS** | 5s interval; 120 checks max |
| 19 | HTTP client polling functional | poc/learning-studio/fleet.js | **PASS** | 30s setInterval fetch verified |
| 20 | Reconnect behavior tested | serve_owner_view.py | **NOT_RUN** | No persistent connections |
| 21 | Reconnect behavior tested | File watchers | **NOT_RUN** | Simple while-sleep loop |
| 22 | Reconnect behavior tested | fleet.js | **NOT_RUN** | setInterval auto-retries on error |
| 23 | Event replay / cursor support | serve_owner_view.py | **NOT_SUPPORTED** | Full snapshot only; no cursor |
| 24 | Event replay / cursor support | check_remote_work.py | **NOT_SUPPORTED** | Full scan each poll |
| 25 | Event replay / cursor support | File watchers | **NOT_SUPPORTED** | Current file state only |
| 26 | Duplicate notification handling | serve_owner_view.py | **PASS** | `combine()` dedupes by message ID |
| 27 | Duplicate notification handling | check_remote_work.py | **PASS** | `reconcile()` prefers ACK |
| 28 | Duplicate notification handling | File watchers | **PASS** | Hash comparison detects change |
| 29 | Duplicate notification handling | fleet.js | **PASS** | Client filters by recipient |
| 30 | Offline buffering | serve_owner_view.py | **NOT_SUPPORTED** | Git is source; errors array only |
| 31 | Offline buffering | check_remote_work.py | **NOT_SUPPORTED** | Git is source; errors array only |
| 32 | Offline buffering | File watchers | **NOT_SUPPORTED** | File is buffer; no queue |
| 33 | Authentication on event endpoints | All systems | **NOT_SUPPORTED** | No auth anywhere |
| 34 | Architecture documents no webhooks | .planning/codebase/INTEGRATIONS.md | **PASS** | Lines 99-105 explicit |
| 35 | Read-only fleet API endpoints respond | serve_owner_view.py | **PASS** | /api/health, /api/fleet, /api/messages/{id} |
| 36 | POST mutations rejected | serve_owner_view.py | **PASS** | 405 Method Not Allowed |
| 37 | Invalid message ID rejected | serve_owner_view.py | **PASS** | 400 Bad Request |
| 38 | Missing message returns 404 | serve_owner_view.py | **PASS** | 404 Not Found |
| 39 | Static asset allowlist enforced | serve_owner_view.py | **PASS** | 404 for non-allowlisted paths |
| 40 | No SSE in fleet.js | poc/learning-studio/fleet.js | **PASS** | Uses fetch + setInterval only |

---

## Summary

| Result Category | Count |
|-----------------|-------|
| **PASS** | 12 |
| **FAIL** | 0 |
| **NOT_RUN** | 3 |
| **NOT_SUPPORTED** | 25 |

---

## Final Determination

**Event Subscription Capability: NOT_SUPPORTED**

No system in the repository implements:
- Authenticated event notification
- Long-poll
- Server-Sent Events (SSE) / EventSource
- Webhook receivers or senders

All coordination uses **pull-based polling only**:
- Git fetch polling (120s)
- File hash polling (5s)
- HTTP client polling (30s)

This is explicitly documented in `.planning/codebase/INTEGRATIONS.md:99-105`:
> "No webhook listening ports or public ingress endpoints. Local coordination between AI agents operates via file change watchers."

---

## Test Commands Executed

```bash
# Start serve_owner_view.py (already running on port 8782)
python tools/coordination/serve_owner_view.py --port 8782

# Test endpoints
curl http://localhost:8782/api/health
curl http://localhost:8782/api/fleet
curl http://localhost:8782/api/messages/16ac168f304f447ea8ff2f98ba3c805a
curl -X POST http://localhost:8782/api/fleet -d '{}' -H "Content-Type: application/json"

# Test check_remote_work.py
python tools/coordination/check_remote_work.py --actor researcher2
python tools/coordination/check_remote_work.py --actor researcher2 --watch

# Verify file watchers
python tools/kilo_mailbox_listener.py  # (requires KILO-DISPATCH.md)
python tools/legion_kilo_mailbox_listener.py --verify
python tools/watch_deepai_reply.py
```

---

## Logs Location

- `logs/serve_owner_view.log` - Server stdout
- `logs/serve_owner_view_err.log` - Server stderr
- All API responses captured in `investigation.md`