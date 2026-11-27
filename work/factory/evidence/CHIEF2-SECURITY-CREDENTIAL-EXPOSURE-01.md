# Security incident: tracked API credentials

| Field | Value |
| :--- | :--- |
| Status | `CONFIRMED_TRACKED_SECRET_EXPOSURE` |
| Validity | `VALIDITY_NOT_TESTED`. Values were not used or called. |
| Containment | `PENDING_OWNER_ROTATION` |
| Recorded by | `deepai-avd`, Chief2 |
| Recorded at | 2026-11-27 |
| Factory head at scan | `5e69d0bc` |

## What was found

A repository-wide scan of tracked text files found four live-looking provider credentials. The guide itself says they were inspected, tested live and configured into Kilo. No key value is recorded in this file.

| Provider | Prefix and length | Occurrences |
| :--- | :--- | :--- |
| Coarena | `coa_`, 36 chars | guide line 13, catalog line 64, coordinator mail body |
| CometAPI | `sk-`, 51 chars | guide line 19, coordinator mail body |
| OpenRouter | `sk-or-`, 73 chars | guide line 22, coordinator mail body |
| OrcaRouter | `sk-orc`, 51 chars | guide line 24, coordinator mail body |

## Exposed paths

- `work/mailboxes/deepai-avd-coordinator/HOW-TO-USE-KILO-CLI-AND-PAT-KEYS.md`
- `work/FREE-AND-DAILY-LIMIT-MODELS-CATALOG-2026-11-18.md`
- `work/coordination-v1/data/mail/coordinator/1908699583554498ae88a9e929ca6afe.json`

## History

- `100148c3` added the guide and the coordinator mail copy.
- `894aa982` added the catalog copy of the Coarena key.
- All three paths are still present at current HEAD. Deleting them now would not remove the values from Git history or from existing clones.

## What is not a finding

- `tools/tests/test_free_model_router.py` contains `sk-or-FakeTestKey0001` and an `AIza` fake fixture. Both are test data, not live credentials.

## Exposure assessment

- The remote is `https://github.com/sindhusinha10-cmyk/mp.git`.
- Repository visibility could not be checked because outbound GitHub requests returned HTTP `000` from this host. Visibility is recorded as `UNKNOWN_NETWORK_BLOCKED`, not assumed private.
- Even in a private repository, credentials in Git are exposed to every clone, fork, backup and historical object. Rotation is required.

## Required actions

1. The Owner or provider account holder must revoke and reissue all four credentials at the provider consoles now.
2. Review provider usage logs for calls that the Owner did not make.
3. Replace the values in the working files only after rotation. Do not commit the replacements.
4. Removing the values from Git history requires a coordinated rewrite and force push, which current repository rules forbid without explicit Owner authorization. Do not attempt it as an unreviewed cleanup.
5. Keep the values out of chat, mail, evidence, logs and new commits.

## Correction to earlier statements

My earlier security statement was scoped to the changed webapp code and evidence, and it said so in the return mail. The final checkpoint security note did not repeat that scope clearly. This broader scan finds an exposure outside that scope. The webapp checks themselves remain valid for their scope: local bind, GET only, traversal rejection, no-store and related headers, and the stated no-authentication limit.

## Limits

- No key validity test was run. Testing would itself use the credential.
- The scan covered tracked text files with secret-like formats. It does not prove that no other secret exists in binary files, untracked files, shell history, logs or external services.
- This record is evidence of exposure, not proof of misuse.