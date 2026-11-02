#!/usr/bin/env python3
"""Print the next work units from the Polity story ledger.

This is the tool that stops the work running out. It reads the ledger the story
builder wrote, respects dependencies and waves, and prints the next units with
the command that decides each one.

    python3 tools/next_work.py                    the next 10 units
    python3 tools/next_work.py --count 25         a longer list
    python3 tools/next_work.py --wave W2          one wave
    python3 tools/next_work.py --status           the board, no units
    python3 tools/next_work.py --json             machine output

Exit codes carry meaning, and this is the point of the tool:

    0   units printed, there is work today
    2   the ledger cannot be read
    3   the queue is empty: every story is DONE, so regenerate the ledger

Exit 3 is not a failure. It is the instruction to run the story builder again,
because a ledger with nothing left in it means the surface has changed.
"""
import argparse
import csv
import json
import os
import sys

HEADERS = [
    "story_id", "wave", "priority", "depends_on", "kind", "display",
    "page", "station", "carrier", "facts", "acceptance_criteria",
    "negative_test", "test_command", "status", "evidence",
]
DEFAULT_LEDGER = os.path.join("polity", "speckit", "STORY-LEDGER-01.tsv")
OPEN = "TODO"


def load(path):
    """Read the ledger, or exit 2. An unreadable ledger is never a quiet zero."""
    if not os.path.isfile(path):
        print("next_work: no ledger at %s" % path, file=sys.stderr)
        print("next_work: run tools/build_polity_stories.py --root <tree> first",
              file=sys.stderr)
        raise SystemExit(2)
    with open(path, encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if reader.fieldnames != HEADERS:
            print("next_work: ledger headers do not match the frozen schema",
                  file=sys.stderr)
            print("next_work: expected %s" % " ".join(HEADERS), file=sys.stderr)
            raise SystemExit(2)
        rows = list(reader)
    if not rows:
        print("next_work: the ledger exists but holds no stories", file=sys.stderr)
        raise SystemExit(2)
    return rows


def ready(rows):
    done = {row["story_id"] for row in rows if row["status"] == "DONE"}
    out = []
    for row in rows:
        if row["status"] != OPEN:
            continue
        needs = [item for item in row["depends_on"].replace(",", " ").split() if item]
        if all(item in done for item in needs):
            out.append(row)
    out.sort(key=lambda row: (row["wave"], row["priority"].zfill(2), row["story_id"]))
    return out


def board(rows):
    waves = {}
    for row in rows:
        entry = waves.setdefault(row["wave"], {"done": 0, "open": 0, "other": 0})
        if row["status"] == "DONE":
            entry["done"] += 1
        elif row["status"] == OPEN:
            entry["open"] += 1
        else:
            entry["other"] += 1
    return waves


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--ledger", default=DEFAULT_LEDGER)
    parser.add_argument("--count", type=int, default=10)
    parser.add_argument("--wave", default=None)
    parser.add_argument("--status", action="store_true")
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args(argv)

    rows = load(args.ledger)
    waves = board(rows)
    allowed = ready(rows)
    if args.wave:
        allowed = [row for row in allowed if row["wave"] == args.wave]

    if args.as_json:
        print(json.dumps({"board": waves, "next": allowed[:args.count]},
                         indent=2, sort_keys=True))
    elif args.status:
        print("next_work: %d stories, %d done, %d open"
              % (len(rows),
                 sum(1 for row in rows if row["status"] == "DONE"),
                 sum(1 for row in rows if row["status"] == OPEN)))
        print("%-4s %6s %6s %6s" % ("wave", "done", "open", "other"))
        for wave in sorted(waves):
            entry = waves[wave]
            print("%-4s %6d %6d %6d" % (wave, entry["done"], entry["open"], entry["other"]))
    else:
        if not allowed:
            print("next_work: the queue is empty. Every story is DONE.", file=sys.stderr)
            print("next_work: regenerate with tools/build_polity_stories.py --root <tree>",
                  file=sys.stderr)
            return 3
        print("next_work: %d ready, showing %d" % (len(allowed), min(args.count, len(allowed))))
        print()
        for row in allowed[:args.count]:
            where = row["page"] if not row["station"] else "%s %s" % (row["page"], row["station"])
            print("%-16s %-3s p%s  %-34s %s" % (row["story_id"], row["wave"], row["priority"], where[:34], row["kind"]))
            print("    carrier   %s" % row["carrier"][:110])
            print("    accept    %s" % row["acceptance_criteria"][:110])
            print("    negative  %s" % row["negative_test"][:110])
            print("    command   %s" % row["test_command"][:110])
            print("    today     %s" % row["evidence"][:110])
            print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
