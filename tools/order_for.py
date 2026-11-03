#!/usr/bin/env python3
"""Print a ready implementor order for one story, out of the ledger.

This replaces hand typed orders. The old way was a prompt in the chat that
restated a unit the ledger already knew, so the two drifted: the ledger said one
thing, the order said another, and the acceptance command lived in prose that
nobody could re-run without retyping it.

    python3 tools/order_for.py --story P-RP01-01c-crown-and-transfer-h-p3-s23
    python3 tools/order_for.py --wave W8 --count 3 --root /tmp/p53
    python3 tools/order_for.py --next --root /tmp/p53

Every order carries: what to build, where, the facts, the acceptance command
with the tree substituted, the negative test, the live sample of the defect, and
the do not list. Nothing in it is typed twice.

Exit 0 printed, 2 no ledger, 5 no such story.
"""
import argparse
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import next_work  # noqa: E402

DO_NOT = """1. no instrument, no register of the auditor's, and no gate is edited in any commit
2. no asset is served whose licence is unknown
3. no authored item is labelled a previous year question
4. no typeface facsimile is called an original handwritten answer
5. no story or ledger row is marked DONE or ACCEPTED; the builder reports DEV_DONE
6. no gloss, actor, consequence or case is deleted to shorten a paragraph
7. no drawing is added that would be true in another station
8. no sentence talks about the page, the build or the round
9. no exit code is reported that was not run, and no count without its command
10. nothing is pushed to the auditor's branch"""


def sample(cell, root, limit=3):
    """The live defect for this unit, from the auditor's own instrument."""
    command = cell["test_command"].replace("<tree>", root or "<tree>")
    parts = command.split()
    if "representation_audit.py" in command:
        code = parts[parts.index("--check") + 1]
        tools = os.path.join(HERE, "representation_audit.py")
        extra = []
        for flag in ("--page", "--station"):
            if flag in parts:
                extra += [flag, parts[parts.index(flag) + 1]]
        proc = subprocess.run([sys.executable, tools, "--root", root or ".",
                               "--check", code] + extra,
                              capture_output=True, text=True)
        return proc.stdout.strip().splitlines()[:limit + 1] or ["(no live sample: run the command)"]
    return ["(the sample is produced by the command above)"]


def render(cell, root):
    where = cell["page"] if not cell["station"] else "%s, station %s" % (cell["page"], cell["station"])
    lines = [
        "STORY     %s" % cell["story_id"],
        "AS A      a candidate reading %s" % where,
        "I WANT    %s" % cell["carrier"],
        "SO THAT   %s" % cell["facts"],
        "",
        "WHERE     %s" % where,
        "TODAY     %s" % cell["evidence"],
        "",
        "ACCEPT    %s" % cell["acceptance_criteria"],
        "COMMAND   %s" % cell["test_command"].replace("<tree>", root or "<tree>"),
        "NEGATIVE  %s" % cell["negative_test"],
        "",
        "LIVE SAMPLE, from the instrument, not from this file",
    ]
    for line in sample(cell, root):
        lines.append("  " + line)
    lines += ["", "DO NOT", DO_NOT, "",
              "STATE     write DEV_DONE in your return when the command exits as the",
              "          acceptance says. Only the auditor writes ACCEPTED."]
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--ledger", default=next_work.DEFAULT_LEDGER)
    parser.add_argument("--story", default=None)
    parser.add_argument("--wave", default=None)
    parser.add_argument("--next", action="store_true", dest="take_next")
    parser.add_argument("--count", type=int, default=1)
    parser.add_argument("--root", default=None, help="the tree the commands run against")
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args(argv)

    rows = next_work.load(args.ledger)
    if args.story:
        picked = [row for row in rows if row["story_id"] == args.story]
        if not picked:
            print("order_for: no story %s in the ledger" % args.story, file=sys.stderr)
            return 5
    else:
        pool = next_work.ready(rows)
        if args.wave:
            pool = [row for row in pool if row["wave"] == args.wave]
        picked = pool[:args.count]
        if not picked:
            print("order_for: nothing ready in that selection", file=sys.stderr)
            return 3

    if args.as_json:
        print(json.dumps(picked, indent=2, sort_keys=True))
        return 0
    rendered = []
    for cell in picked:
        text = render(cell, args.root)
        if cell["wave"] == "W2":
            text += ("\n\nBINDING D-6 VISUAL STANDARD\n"
                     "Static, high-contrast, print-ready plate in 16:9 or 4:3. "
                     "No interactive or runtime elements. Mechanical gates check syntax only; "
                     "pedagogical aesthetics and scene fidelity are editorial sign-off, not an automated pass.")
        rendered.append(text)
    print("\n\n" + ("\n\n" + "=" * 78 + "\n\n").join(rendered))
    return 0


if __name__ == "__main__":
    sys.exit(main())
