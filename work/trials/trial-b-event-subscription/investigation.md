# Trial B: Supported Event Subscription - Investigation Report

**Date:** 2026-11-19  
**Investigator:** Trial B Subagent  
**Objective:** Inspect whether actual existing server/host supports authenticated event notification, long-poll, SSE or webhook. Implement only where documented and available; otherwise report NOT_SUPPORTED.

---

## 1. Test Environment Setup

**Isolated Test Directory:** `work/trials/trial-b-event-subscription/`  
**Logs Directory:** `work/trials/trial-b-event-subscription/logs/`

---

## 2. Systems Investigated

### 2.1 serve_owner_view.py (tools/coordination/serve_owner_view.py)

**Purpose:** Read-only owner-view adapter for Learning Studio POC. Fetches Git records every 120 seconds.

**HTTP Endpoints:**
- `GET /api/fleet` - Returns fleet snapshot (stories, messages, roster, refs, errors)
- `GET /api/health` - Returns health status (health, observed_at, errors, scope)
- `GET /api/messages/{id}` - Returns specific message by 32-char hex ID
- `POST /*` - Returns 405 (Read-only POC: mutations require approved authenticated integration)
- Static assets: `/`, `/index.html`, `/app.js`, `/style.css`, `/data.json`, `/fleet.html`, `/fleet.js`, `/fleet.css`

**Authentication:** None. No authentication headers checked or required.

**Event Infrastructure:** 
- **NO SSE/EventSource endpoints**
- **NO WebSocket endpoints**
- **NO Webhook endpoints**
- **NO Long-poll endpoints**
- Backend polls Git every 120 seconds (daemon thread)
- Frontend (fleet.js) polls `/api/fleet` every 30 seconds via `setInterval`

**Reconnect Behavior:** N/A (stateless HTTP polling only)

**Event Replay/Cursor:** N/A (full snapshot returned each poll; no cursor parameter)

**Duplicate Notification Handling:** N/A (client deduplicates by message ID in `combine()` function)

**Offline Buffering:** N/A (no server-side event queue; Git is source of truth)

---

### 2.2 check_remote_work.py (tools/coordination/check_remote_work.py)

**Purpose:** Read published inbox/pool from Git refs without merging.

**Mechanism:**
- Git fetch from `origin` for branches `arena/deepai-master-factory` and `arena/0bc8aeb1-mp`
- Scans `work/coordination-v1/data/mail/{actor}/` for JSON messages
- Scans `work/coordination-v1/data/stories/` for story records
- Reconciles duplicate message IDs (ACK on receiver branch takes precedence)

**Polling:**
- Baseline check (check 0)
- Optional `--watch` mode: up to 5 additional checks at 120-second intervals
- Stops early if unread messages, assigned records, or ready candidates found
- After 5 unanswered checks: prints "STOP: five checks completed; manual resume/checkpoint required"

**Authentication:** None. Uses Git credentials from environment.

**Event Infrastructure:** 
- **NO SSE/EventSource**
- **NO Webhooks**
- **NO Long-poll** (simple sleep 120s between fetches)
- File-based polling only

---

### 2.3 File-based Watchers

#### kilo_mailbox_listener.py (tools/kilo_mailbox_listener.py)
- Watches `work/topics/history-modern/h16/KILO-DISPATCH.md` for changes (SHA-256 hash comparison)
- Poll interval: 5 seconds
- Triggers `kilo.exe run --auto` on change
- Writes status to `KILO-STATUS.md`

#### legion_kilo_mailbox_listener.py (tools/legion_kilo_mailbox_listener.py)
- Watches `work/topics/history-modern/legion/LEGION-KILO-DISPATCH.md`
- Poll interval: configurable (default 5 seconds)
- Supports `--verify` (preflight test) and `--daemon` modes
- Acknowledges dispatches by appending to status ledger

#### watch_deepai_reply.py (tools/watch_deepai_reply.py)
- Watches `work/topics/history-modern/h16/COORDINATION-DEEPAI-KILO.md`
- Poll interval: 5 seconds
- Max 120 checks (10 minutes)
- Exits on first detected change

**Common Characteristics:**
- All use file hash polling (SHA-256)
- No event subscription mechanism
- No authentication
- No reconnect logic (simple loop with sleep)
- No event replay (only current file state)
- No duplicate handling beyond hash comparison
- No offline buffering (file is the buffer)

---

### 2.4 Factory Studio Webapp (poc/learning-studio/ and webapp/)

**poc/learning-studio/** - Static POC served via `python -m http.server`
- `fleet.js` polls `/api/fleet` every 30 seconds via `fetch()` + `setInterval`
- No EventSource, WebSocket, or long-poll usage
- Message detail fetched on-demand via `fetch('/api/messages/{id}')`

**webapp/** - Next.js application
- API routes: `/api/fleet`, `/api/health`, `/api/messages/[id]` (all GET only)
- Owner dashboard (`src/app/owner/page.tsx`) - server-side rendered, no live updates
- No SSE routes (`export const dynamic = 'force-dynamic'` but no streaming)
- No WebSocket server
- No webhook endpoints

---

### 2.5 Architecture Documentation (.planning/codebase/INTEGRATIONS.md)

**Explicit Statement (lines 99-105):**
> ## Webhooks & Callbacks
> **Incoming:** None: No webhook listening ports or public ingress endpoints. Local coordination between AI agents operates via file change watchers (`tools/watch_deepai_reply.py`, `tools/kilo_mailbox_listener.py`).
> **Outgoing:** None: Model requests are direct synchronous HTTPS JSON calls executed through Python `urllib.request`.

---

## 3. Test Results Summary

### 3.1 serve_owner_view.py Endpoint Tests (port 8782)

| Endpoint | Method | Status | Notes |
|----------|--------|--------|-------|
| `/api/health` | GET | 200 OK | Returns `{health, observed_at, errors, scope}` |
| `/api/fleet` | GET | 200 OK | Returns full snapshot (refs, stories, messages, roster, migration, health, runtime_presence, scope) |
| `/api/messages/{id}` | GET | 200 OK | Returns full message with body |
| `/api/messages/invalid` | GET | 400 | Invalid message ID format |
| `/api/messages/missing` | GET | 404 | Message not found in fetched records |
| `/api/fleet` | POST | Connection closed | Server returns 405 (code path), connection terminated |
| `/api/unknown` | GET | 404 | Unknown read-only endpoint |

### 3.2 check_remote_work.py Test

```bash
python tools/coordination/check_remote_work.py --actor researcher2
```
- Returns JSON with `check`, `unread`, `pool`, `ready_candidates`, `assigned_records`, `errors`, `warning`
- `--watch` mode performs up to 5 additional 120-second polls
- No event subscription capability

### 3.3 Event Capability Matrix

| Capability | serve_owner_view.py | check_remote_work.py | File Watchers | webapp/ | poc/learning-studio/ |
|------------|---------------------|----------------------|---------------|---------|---------------------|
| Authenticated Event Notification | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED |
| Long-poll | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED |
| SSE / EventSource | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED |
| Webhook (incoming) | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED |
| Webhook (outgoing) | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED | ❌ NOT_SUPPORTED |
| Polling (Git) | ✅ 120s interval | ✅ 120s interval | ❌ | ❌ | ❌ |
| Polling (File hash) | ❌ | ❌ | ✅ 5s interval | ❌ | ❌ |
| Polling (HTTP) | ❌ (server) | ❌ | ❌ | ❌ | ✅ 30s interval (client) |
| Reconnect Logic | N/A | N/A | Simple loop | N/A | N/A |
| Event Replay / Cursor | N/A | N/A | N/A | N/A | N/A |
| Duplicate Handling | `combine()` by ID | `reconcile()` by ID | Hash comparison | N/A | Client-side by ID |
| Offline Buffering | Git is source | Git is source | File is buffer | N/A | N/A |
| Authentication | None | Git credentials | None | None | None |

---

## 4. Limitations Identified

1. **No push-based event delivery** - All systems use pull/polling only
2. **No authentication on event endpoints** - No JWT, API keys, or session auth on any HTTP endpoint
3. **No event streaming protocol** - No SSE, WebSocket, or long-poll implementation
4. **No webhook infrastructure** - Confirmed by architecture documentation
5. **No event replay/cursor mechanism** - Full snapshots only; no incremental sync
6. **No server-side event queue** - Git filesystem is the only durable store
7. **Client-side polling only** - fleet.js uses 30s `setInterval`; no exponential backoff
8. **No duplicate detection at transport level** - Only application-level deduplication by message ID
9. **No offline buffering guarantee** - If Git fetch fails, errors array populated but no retry queue

---

## 5. Evidence References

- `tools/coordination/serve_owner_view.py:87-110` - Handler with endpoint definitions
- `tools/coordination/serve_owner_view.py:115-120` - 120s Git polling loop
- `tools/coordination/check_remote_work.py:30-54` - Git fetch and scan logic
- `tools/coordination/check_remote_work.py:70-76` - 5x120s watch loop
- `tools/kilo_mailbox_listener.py:49-52` - 5s file hash polling
- `tools/legion_kilo_mailbox_listener.py:103-119` - 5s file hash polling with ack
- `poc/learning-studio/fleet.js:23,57` - 30s HTTP polling via fetch/setInterval
- `.planning/codebase/INTEGRATIONS.md:99-105` - Explicit "No webhooks" statement
- `poc/learning-studio/README.md:69` - "Backend polls Git every 120 seconds; this page refreshes every 30 seconds"

---

## 6. Conclusion

**NO EVENT SUBSCRIPTION INFRASTRUCTURE EXISTS** in any of the investigated systems. All coordination operates via:
- Git polling (120s interval)
- File hash polling (5s interval)  
- HTTP client polling (30s interval)

All event subscription capabilities (authenticated event notification, long-poll, SSE, webhook) are **NOT_SUPPORTED**.

The architecture explicitly documents this design choice: "Local coordination between AI agents operates via file change watchers" with "No webhook listening ports or public ingress endpoints."

---

## 7. Logs Generated

- `logs/serve_owner_view.log` - Server stdout (if captured)
- `logs/serve_owner_view_err.log` - Server stderr (if captured)
- API test outputs captured in this report