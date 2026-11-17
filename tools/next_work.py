#!/usr/bin/env python3
"""Print the next work units from the Polity story ledger.

The queue is generated from the book, so it cannot run out while the book is
unfinished, and it cannot hand out a unit that is already done, already built
and awaiting audit, or blocked on something outside the builder's control.

    python3 tools/next_work.py                    the next 10 units
    python3 tools/next_work.py --count 25         a longer list
    python3 tools/next_work.py --wave W8          one wave
    python3 tools/next_work.py --status           the board, no units

Exit codes carry meaning, and this is the point of the tool:

    0   units printed, there is work today
    2   the ledger cannot be read, so nothing may be claimed
    3   nothing open and nothing blocked: every story is ACCEPTED, so regenerate
    4   nothing open, but some stories are BLOCKED: a ruling is needed, not a pass

Exit 3 is the instruction to rebuild the ledger. Exit 4 is the instruction to
escalate, because no amount of building clears a blocker.

States, per amendment A-01:

    TODO       open, and this tool will hand it out
    DEV_DONE   built and self tested by the implementor, awaiting the auditor
    ACCEPTED   verified by the auditor on a fresh unpack. Only this counts as done
    BLOCKED    cannot be built until the blocker in blocked_by is cleared
"""
import argparse
import csv
import json
import os
import sys

HEADERS = [
    "story_id", "wave", "priority", "depends_on", "kind",
    "display", "page", "station", "carrier", "facts",
    "acceptance_criteria", "negative_test", "test_command", "status", "evidence",
    "blocked_by",
]
DEFAULT_LEDGER = os.path.join("polity", "speckit", "STORY-LEDGER-01.tsv")

OPEN = "TODO"
DEV_DONE = "DEV_DONE"
ACCEPTED = "ACCEPTED"
BLOCKED = "BLOCKED"
CLOSED = {ACCEPTED, "DONE"}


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
            print("next_work: ledger headers do not match the frozen schema", file=sys.stderr)
            print("next_work: expected %s" % " ".join(HEADERS), file=sys.stderr)
            raise SystemExit(2)
        rows = list(reader)
    if not rows:
        print("next_work: the ledger exists but holds no stories", file=sys.stderr)
        raise SystemExit(2)
    for row in rows:
        if row.get("blocked_by") is None:
            row["blocked_by"] = ""
    return rows


def ready(rows):
    """Open, unblocked, and every dependency closed."""
    done = {row["story_id"] for row in rows if row["status"] in CLOSED}
    out = []
    for row in rows:
        if row["status"] != OPEN or row.get("blocked_by"):
            continue
        needs = [item for item in row["depends_on"].replace(",", " ").split() if item]
        if all(item in done for item in needs):
            out.append(row)
    out.sort(key=lambda row: (row["priority"].zfill(2), row["wave"], row["story_id"]))
    return out


def board(rows):
    waves = {}
    for row in rows:
        entry = waves.setdefault(row["wave"], {"open": 0, "dev": 0, "accepted": 0,
                                               "blocked": 0, "other": 0})
        if row["status"] in CLOSED:
            entry["accepted"] += 1
        elif row["status"] == OPEN and row.get("blocked_by"):
            entry["blocked"] += 1
        elif row["status"] == OPEN:
            entry["open"] += 1
        elif row["status"] == DEV_DONE:
            entry["dev"] += 1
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

    blocked = [row for row in rows if row["status"] == OPEN and row.get("blocked_by")]
    totals = {
        "stories": len(rows),
        "open": sum(1 for row in rows if row["status"] == OPEN and not row.get("blocked_by")),
        "dev_done": sum(1 for row in rows if row["status"] == DEV_DONE),
        "accepted": sum(1 for row in rows if row["status"] in CLOSED),
        "blocked": len(blocked),
    }

    if args.as_json:
        print(json.dumps({"totals": totals, "board": waves,
                          "next": allowed[:args.count]}, indent=2, sort_keys=True))
    elif args.status:
        print("next_work: %d stories, %d open, %d dev done, %d accepted, %d blocked"
              % (totals["stories"], totals["open"], totals["dev_done"],
                 totals["accepted"], totals["blocked"]))
        print("%-4s %6s %6s %6s %8s %6s" % ("wave", "open", "dev", "acc", "blocked", "other"))
        for wave in sorted(waves):
            entry = waves[wave]
            print("%-4s %6d %6d %6d %8d %6d"
                  % (wave, entry["open"], entry["dev"], entry["accepted"],
                     entry["blocked"], entry["other"]))
        if blocked:
            print()
            print("blocked, and why")
            reasons = {}
            for row in blocked:
                reasons.setdefault(row["blocked_by"], []).append(row["story_id"])
            for reason, ids in sorted(reasons.items()):
                print("  %-58s %3d  %s" % (reason[:58], len(ids), " ".join(ids[:4])))
    else:
        if not allowed:
            if blocked:
                print("next_work: nothing open, %d story(s) blocked" % len(blocked),
                      file=sys.stderr)
                for reason, count in sorted({row["blocked_by"]: sum(
                        1 for other in blocked if other["blocked_by"] == row["blocked_by"])
                        for row in blocked}.items()):
                    print("next_work:   %d %s" % (count, reason), file=sys.stderr)
                print("next_work: a ruling is needed before this queue can move",
                      file=sys.stderr)
                return 4
            print("next_work: the queue is empty. Every story is ACCEPTED.", file=sys.stderr)
            print("next_work: regenerate with tools/build_polity_stories.py --root <tree>",
                  file=sys.stderr)
            return 3
        print("next_work: %d ready, showing %d" % (len(allowed), min(args.count, len(allowed))))
        print()
        for row in allowed[:args.count]:
            where = row["page"] if not row["station"] else "%s %s" % (row["page"], row["station"])
            print("%-34s %-3s p%s  %s" % (row["story_id"], row["wave"], row["priority"], where[:44]))
            print("    carrier   %s" % row["carrier"][:110])
            print("    accept    %s" % row["acceptance_criteria"][:110])
            print("    command   %s" % row["test_command"][:110])
            print("    today     %s" % row["evidence"][:110])
            print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
