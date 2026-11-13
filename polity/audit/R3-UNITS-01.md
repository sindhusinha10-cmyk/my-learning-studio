# R3 units: the 19 counts the tool calls a defect, and the chapter that would fix them

**Written at R3 from `python3 tools/check_units.py`, so the round that may edit prose has the list and
not a memory.** Item 0.2 of `R3-IMPLEMENTATION-01.md` asks for every row the tool prints as *"the only
count of its class in this station, and no base word within a sentence of it"* to be fixed. Section 14 of
the same sheet forbids a chapter edit beyond the two markers this round makes. **The narrower instruction
wins, and the fix is deferred with the list named.**

Each row needs one thing: the noun the number counts, spelled out where the number is printed, so a
reader cannot read the count against the wrong base.

| page | station | count | noun |
|---|---|---|---:|
| 01c-crown-and-transfer.html | `p3-s7` | 1.20 | articles |
| 01c-crown-and-transfer.html | `p3-s14` | 1.27 | members |
| 01c-crown-and-transfer.html | `p3-s15` | 1.28 | provinces |
| 02-making-of-constitution.html | `s2-17` | 2.17 | seats |
| 03a-the-assembly.html | `s3a-1` | 3.1 | seats |
| 03b-the-charges.html | `s3b-1` | 3.10 | seats |
| 03c-the-legacy.html | `s3c-2` | 3.22 | seats |
| 05-preamble.html | `s4-11` | 4.11 | members |
| 06-citizenship.html | `s5-1` | 5.1 | states |
| 07-union-and-territories.html | `s6-9` | 6.9 | states |
| 08a-architecture-of-rights.html | `s7a-10` | 7.10 | articles |
| 08b-equality-and-freedom.html | `s7b-3` | 7.16 | states |
| 11-system-of-government.html | `s10-2` | 10.2 | provinces |
| 11-system-of-government.html | `s10-10` | 10.10 | members |
| 13-union-legislature.html | `s12-11` | 12.11 | members |
| 21-local-government.html | `s20-6` | 20.6 | entries |
| 22-uts-scheduled-tribal-areas.html | `s21-1` | 21.1 | judge |
| 22-uts-scheduled-tribal-areas.html | `s21-4` | 21.4 | members |
| 22-uts-scheduled-tribal-areas.html | `s21-6` | 21.6 | judge |

The other 22 rows the tool prints are pairs it reads as a count and its base, and are explained
rather than fixed: the base is in the sentence and the tool cannot see that it is.

Measured: `python3 tools/check_units.py` prints `19 count(s) without a base on 32 page(s)`, exit 0.
