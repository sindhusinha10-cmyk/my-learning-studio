# Entailment report, written by `polity/research/check_entailment.py`

Schema clean is not the same as true. This table counts the blocks whose claim has been
checked against a registered source text, and the blocks that have not been checked yet.

| | Blocks |
|---|---:|
| entailment verified | 1 |
| unchecked, no seven field attestation | 358 |
| failed | 0 |

| Part | verified | unchecked | failed |
|---|---:|---:|---:|
| `part-11.md` | 1 | 64 | 0 |
| `part-12.md` | 0 | 54 | 0 |
| `part-14.md` | 0 | 73 | 0 |
| `part-15.md` | 0 | 86 | 0 |
| `part-16.md` | 0 | 81 | 0 |

## Refusals

None. Every enrolled block followed from its registered source.

## How to enrol a block

Add the source to `polity/research/sources/register.json` with its exact text, the url it
was read at and the date, then add `SOURCE_ID`, `LOCATOR`, `ENTAILS`, `SOURCE_HASH`,
`VERIFIED_BY`, `VERIFIED_ON` and, for a CURRENT or JUDGMENT block, `REVIEW_BY` to the block.
The hash is the first twelve characters of the sha256 of the registered text.
