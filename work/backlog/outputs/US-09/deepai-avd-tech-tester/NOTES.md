# US-09 technical notes

Worker: deepai-avd-tech-tester. Technical evidence only, not acceptance.

## What was run

```
python work/topics/history-modern/legion/staging-h20/tests/t_harness.py
```

Twice, consecutively, from the repository root, on Python 3.14.7. Both runs exited 0 and produced byte-identical JSON, so the harness is deterministic on these bytes.

## What the chief-authored evidence file left out, and what is now recorded

| Acceptance item | Chief file | This evidence file |
|---|---|---|
| raw Git hash | absent | git rev-parse HEAD:path gives blob 16c56d72be6a70e21d885ca594c703bd09243277 at 125142 bytes |
| working-tree hash | sha256 only | sha256 7cf23dc9 plus git hash-object 16c56d72 |
| explicit normalization | stated as CRLF vs LF, 414 bytes | confirmed: worktree 125556 bytes, blob 125142 bytes, delta 414 equals 414 CR characters |
| environment | absent | Python version, implementation and platform recorded |
| actual rerun | one run, no command | command recorded, two runs, both exit 0, identical stdout |
| failures preserved | T4 FAIL preserved | T4 FAIL preserved unchanged |
| vacuous checks | T5 noted as vacuous in prose | T5 flagged as a vacuous pass with the code reason (svg_count 0) |

## What is still not established

T4 still fails: the staging file has 190 claim-coverage rows but no MP section, so the rule that every MP fact row exists in the TSV is not met. T5 passes only because the file contains no SVG at all, which means the visual-twin rule tested nothing. Both are real content gaps, and neither is fixed here, because repairing the artifact to make a test pass is exactly what the story forbids.

Browser rendering, screen-reader behaviour and physical print proofing remain NOT_RUN.

## Comparison with the chief file

No divergence found in the six test verdicts: T1, T2, T3 and T6 pass, T4 fails, T5 passes vacuously. The chief file's normalization diagnosis is correct. Its acceptance gap was the missing environment, command and rerun record, which this file supplies.
