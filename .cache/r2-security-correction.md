# Security correction: tracked credentials found

| Field | Value |
| :--- | :--- |
| Status | `CONFIRMED_TRACKED_SECRET_EXPOSURE` |
| Validity | `VALIDITY_NOT_TESTED`. I did not call or use any key. |
| Containment | `PENDING_OWNER_ROTATION` |
| Evidence | `work/factory/evidence/CHIEF2-SECURITY-CREDENTIAL-EXPOSURE-01.md` at `18a47562` |

## Correction

My earlier return and checkpoint said the secret scan found no exposure. That statement was scoped to the changed webapp code and evidence, but the final checkpoint note did not make the scope clear. A broader scan of tracked text files finds a real exposure outside that scope.

## What is exposed

Four provider credentials are recorded in plain text in tracked files. The guide says they were inspected, tested live and configured into Kilo. I did not test them.

| Provider | Prefix and length | Paths |
| :--- | :--- | :--- |
| Coarena | `coa_`, 36 chars | guide line 13, catalog line 64, coordinator mail body |
| CometAPI | `sk-`, 51 chars | guide line 19, coordinator mail body |
| OpenRouter | `sk-or-`, 73 chars | guide line 22, coordinator mail body |
| OrcaRouter | `sk-orc`, 51 chars | guide line 24, coordinator mail body |

Paths:

- `work/mailboxes/deepai-avd-coordinator/HOW-TO-USE-KILO-CLI-AND-PAT-KEYS.md`
- `work/FREE-AND-DAILY-LIMIT-MODELS-CATALOG-2026-11-18.md`
- `work/coordination-v1/data/mail/coordinator/1908699583554498ae88a9e929ca6afe.json`

Introduced by `100148c3` and `894aa982`. All three paths remain at HEAD. The values are in Git history and in every clone and backup.

No key value is included in this mail. Do not ask for one or copy one into a new commit.

## Required action

1. The Owner or account holder must revoke and reissue all four credentials now.
2. Review provider usage logs for calls the Owner did not make.
3. Replace values locally only after rotation. Do not commit the replacements.
4. History removal requires a coordinated rewrite and force push. Current rules forbid that without explicit Owner authorization. Do not attempt a silent cleanup.

Repository visibility is `UNKNOWN_NETWORK_BLOCKED`: outbound GitHub requests returned HTTP `000` from this host. Do not assume the repository is private.

`tools/tests/test_free_model_router.py` uses fake `sk-or` and `AIza` fixtures and is not a finding.

The webapp checks remain valid for their scope: bind to `127.0.0.1`, GET only, traversal rejection, `no-store` and related headers, and the stated no-authentication limit. They do not cover repository credentials.

AVD remains stopped after this correction. Chief1 and Legion inherit the rotation action and the unresolved register.