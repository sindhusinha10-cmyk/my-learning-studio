# Frozen Artifact Register

Status: ACTIVE
Date: 2026-11-18 (IST)

## Current frozen commit

`6f9aedad1808b218cd609968e646167db520bd7d`

Branch: `origin/arena/deepai-master-factory`
Parent: `f3cb4d1670b7e4712c52562050f98fbf9b832a23`
Subject: `fix(factory): commit exact CRLF blobs for draft-r4 and draft-r4-claims matching frozen SHA-256`

## Frozen files

| File | Bytes | CRLF count | SHA-256 |
|---|---:|---:|---|
| `work/topics/history-1858/content/draft-r4.html` | 53,257 | 937 | `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` |
| `work/topics/history-1858/content/draft-r4-claims.yaml` | 25,399 | 634 | `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` |

Verification command:

```bash
git show 6f9aeda:work/topics/history-1858/content/draft-r4.html | sha256sum
git show 6f9aeda:work/topics/history-1858/content/draft-r4-claims.yaml | sha256sum
```

## Superseded or non-frozen references

- `524885b460b9e9987c81adc083f530c2ea3626b7` contains LF-normalized copies. The HTML is 52,320 bytes with SHA-256 `0fc3ec7de0d276d27ccad52a43eb4e1372cfa576ea6e5ba84ff9eb33ba756c76`; the claims file is 24,765 bytes with SHA-256 `a2b13a325c21640319f1ecda04f250471c24f284cb72c24ba54254e21e4455f8`. It is not the frozen artifact.
- `f3cb4d1670b7e4712c52562050f98fbf9b832a23` adds the preserve-bytes rule but still serves LF-normalized blobs for the two r4 files. It is not the frozen artifact.
- Local commit `305fb84b075960902e86f411d8e36d63281a8b36` contains the exact CRLF bytes in this workspace. It is a valid local reference but is not the current remote frozen commit.

## Review binding

The reviews `AUD2-H1858-R4`, `AUD3-H1858-R4`, and `PA-H1858-R4` are bound to the frozen SHA-256 values above, not to an arbitrary branch tip. A later commit may carry the same blobs, but the reviewed artifact is the pair of hashes.

Caveat recorded on 2026-11-18: the r4 review records name local HEAD `350bdf3b326b92f4402890481fad206a845c2c5c`, where the reviewed tree was still untracked. The records were created against working-tree files, then committed into arena history. Their hash binding is valid for the frozen bytes, but they do not prove that the review ran at `6f9aeda`. Do not use those records as commit-level provenance for that commit; use the byte hashes plus this register.

## Release boundary

The freeze preserves byte identity. It does not approve release.

Release remains held on the applicable gates:

- primary Act and Proclamation provenance
- Section 41 and Council composition questions
- rights and edition decisions
- visual matrix gate
- human learner probe
- assistive-technology screen-reader run
- integrated build check

No generated image may be used to satisfy the 1858 SVG requirement.
