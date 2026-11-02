# Polity spec kit 02: the technical plan

## 1. The shape of the system

```text
polity/book/src/*.html        authored chapter source, figure tokens
polity/book/*.html            BUILT pages, what a reader opens, never hand edited
polity/book/back/*.html       built back matter, appendix and cards
polity/book/index.html        the contents, 56 links, all resolving
polity/assets/img/            76 rasters on disk, 7 served today
tools/                        every gate, every builder, every probe
polity/speckit/               this kit
polity/blueprints/chapters/   29 chapter blueprints, display 01 to 28
polity/work/                  article ledger, gate runs, doubts log
```

**One rule holds the system together: source is authored, readers are built.** Nothing under `polity/book/` is edited by hand. A change goes to `src/`, then `build_book.py` runs, then the gates run on the output.

## 2. The toolchain, in the order it runs

| Stage | Command | Exit meaning |
|---|---|---|
| Build | `python3 tools/build_book.py` | pages written |
| Build check | `python3 tools/build_book.py --check` | 0 none, 1 drift, 2 unreadable |
| Gate suite | `bash tools/run_all_gates.sh` | 0 twelve of twelve green |
| Gate summary | `python3 tools/check_all.py` | 0 all green, prints the board |
| Advisory census | `python3 tools/census_built_surface.py --root polity/book` | 0 clean, 1 findings, 2 unreadable |
| Blueprint parity | `python3 tools/blueprint_parity.py --root <tree>` | 0 match, 1 mismatch, 2 unreadable |
| Story ledger | `python3 tools/build_polity_stories.py --root <tree>` | 0 written, 1 drift, 2 unreadable |
| Next unit | `python3 tools/next_work.py` | 0 work today, 2 no ledger, 3 queue empty |
| Probes | `python3 tools/probes/plate_exemption_probe.py --root <tree>` | 0 refused, 1 accepted, 2 unreadable |
| Dashes | `python3 tools/nodash.py` | 0 clean, 1 a dash exists |

**Every tool uses the same exit convention: 2 means "I could not read the thing", and it is never 0.** The worst failure in this project's history was a check that passed by skipping pages.

## 3. Ownership

| Artefact | Written by | Read by | May be edited by |
|---|---|---|---|
| `polity/book/src`, then built pages | implementor | everyone | implementor only |
| `tools/census_built_surface.py` and its tests | Auditor 1 | implementor, reviewers | Auditor 1 only |
| `tools/blueprint_parity.py` | Auditor 1 | implementor | Auditor 1 only |
| `tools/check_plates.py` and the twelve gates | implementor | Auditor 1 | implementor, with a test, in its own commit |
| `polity/speckit/STORY-LEDGER-01.tsv` | generated | everyone | nobody by hand |
| `polity/blueprints/chapters/*` | generated from served, then authored | implementor | whoever regenerates it |
| Certificates | Auditor 1 | Chief Architect | nobody |

## 4. Reproducing any number in this kit

The served pages live on the implementor branch, so every count in this kit names an extracted tree:

```text
git fetch origin 'refs/heads/*:refs/remotes/origin/*'
rm -rf /tmp/p51 && mkdir -p /tmp/p51
git archive origin/arena/fee670f7-mp | tar -x -C /tmp/p51
cd /tmp/p51 && bash tools/run_all_gates.sh        EXIT 0
cd /home/user/mp
python3 tools/census_built_surface.py --root /tmp/p51/polity/book
python3 tools/blueprint_parity.py --root /tmp/p51
python3 tools/build_polity_stories.py --root /tmp/p51
```

**A number that cannot be reproduced from these six lines is not a number, it is a memory.**

## 5. The five station id families, which a gate must read

The book numbers its sections five ways and a check that reads one of them under-reports by 110 stations:

```text
s2-1     the main chapters            326
p3-s7    the historical parts          42
s3a-0    the assembly chapters         23
s3b-4    the charges chapters          25
s3c-11   the legacy chapters           20
total                                 436
```

**A station heading is an `h2` carrying `data-nav`.** That is the whole definition, and it is the definition every tool uses.

## 6. Known fragility, stated so it is not discovered later

1. The census reads HTML by pattern, not by rendering. A figure injected by script is invisible to it.
2. `check_units.py` exits 0 while reporting 20 findings. The story for it names the number to drive to zero, not the exit code.
3. Two pages in `polity/book` are redirect stubs, `01a-historical-background` and `01b-crown-rule`. Both tools skip them, and skipping is named in the code.
