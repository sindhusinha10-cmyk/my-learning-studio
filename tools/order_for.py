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
import csv
import json
import os
import re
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


def chapter_milestone(chapter_number):
    """Map a generated chapter blueprint to its built source pages."""
    prefix = "%02d-" % chapter_number
    directory = os.path.join(os.path.dirname(HERE), "polity", "blueprints", "chapters")
    matches = [name for name in os.listdir(directory)
               if name.startswith(prefix) and name.endswith(".md")]
    if len(matches) != 1:
        raise ValueError("expected one blueprint for display %02d, found %d"
                         % (chapter_number, len(matches)))
    path = os.path.join(directory, matches[0])
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    title_match = re.search(r"^# Chapter \d+ [·|] (.+)$", text, re.M)
    files_match = re.search(r"^\*\*Files\.\*\*([^\n]*)", text, re.M)
    if not title_match or not files_match:
        raise ValueError("chapter blueprint lacks its title or Files line: %s" % path)
    pages = set(re.findall(r"`([^`]+\.html)`", files_match.group(1)))
    if not pages:
        raise ValueError("chapter blueprint lists no built HTML pages: %s" % path)
    return title_match.group(1).strip(), sorted(pages)


def open_math_stations(root):
    """Read structural-mechanics priority from the current measured register."""
    candidates = []
    if root:
        candidates.append(os.path.join(root, "polity", "audit", "MATH-DUTY-01.tsv"))
    candidates.append(os.path.join(os.path.dirname(HERE), "polity", "audit",
                                   "MATH-DUTY-01.tsv"))
    path = next((candidate for candidate in candidates if os.path.isfile(candidate)), None)
    if not path:
        return set()
    with open(path, encoding="utf-8", newline="") as handle:
        return {(row["page"], row["station"])
                for row in csv.DictReader(handle, delimiter="\t")
                if row.get("status") == "OPEN"}


def interleave_d6(rows, root):
    """Pair queue W2 visuals with same-station W8 content; open math goes first."""
    selected = list(rows)
    math = open_math_stations(root)
    visuals = [(index, row) for index, row in enumerate(selected)
               if row["wave"] == "W2" and row["kind"] == "station-visual"]
    used = set()
    pairs = []
    for index, visual in visuals:
        key = (visual["page"], visual["station"])
        candidates = [(j, row) for j, row in enumerate(selected)
                      if j not in used and row["wave"] == "W8"
                      and row["page"] == key[0] and row["station"] == key[1]]
        if not candidates:
            continue
        is_math = key in math
        candidates.sort(key=lambda item: (
            0 if is_math and item[1]["kind"] == "arithmetic" else
            1 if item[1]["kind"] == "prose" else 2,
            item[0]))
        content_index, content = candidates[0]
        used.add(index)
        used.add(content_index)
        pairs.append((0 if is_math else 1, index, visual, content))

    pairs.sort(key=lambda pair: (pair[0], pair[1]))
    ordered = []
    for _, _, visual, content in pairs:
        ordered.extend((visual, content))
    ordered.extend(row for index, row in enumerate(selected) if index not in used)
    return ordered, len(pairs), sum(1 for priority, _, _, _ in pairs if priority == 0)


def render_milestone(chapter_number, title, pages, ready_rows, blocked_rows, root):
    page_set = set(pages)
    selected = [row for row in ready_rows if row["page"] in page_set]
    selected, paired_count, mechanical_pairs = interleave_d6(selected, root)
    blocked = [row for row in blocked_rows if row["page"] in page_set]
    volume_wide = [row for row in ready_rows
                   if row["page"] in ("all", "tools/check_plates.py")]
    if not selected:
        return "", 3
    lines = [
        "MILESTONE %02d | %s" % (chapter_number, title),
        "PAGES    %s" % "; ".join(pages),
        "SCOPE    chapter-level batch; the story rows below are station and defect evidence, not separate approvals",
        "QUEUE    %d ready row(s), %d blocked row(s) held outside the batch" % (len(selected), len(blocked)),
        "D-6      %d same-station W2/W8 pairs; %d open-math pair(s) go first" %
        (paired_count, mechanical_pairs),
        "",
        "ACCEPTANCE",
        "Submit this chapter as one batch. Every listed unblocked row must meet its own acceptance criteria. "
        "Keep its station rows as the evidence checklist. Run the listed commands, then the full board and print regression.",
        "",
        "EVIDENCE FROM THE GENERATED LEDGER",
        "| Story | Wave | Kind | Station | Today | Carrier | Accept | Command | Negative |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for row in selected:
        station = row["station"] or "page"
        command = row["test_command"].replace("<tree>", root or "<tree>")
        cells = [row["story_id"], row["wave"], row["kind"], station,
                 row["evidence"], row["carrier"], row["acceptance_criteria"], command,
                 row["negative_test"]]
        lines.append("| " + " | ".join(str(cell).replace("|", "\\|").replace("\n", " ")
                                          for cell in cells) + " |")
    if blocked:
        lines += ["", "BLOCKED AND NOT ASSIGNED"]
        for row in blocked:
            lines.append("- %s: %s; held because %s" %
                         (row["story_id"], row["page"], row["blocked_by"]))
    if volume_wide:
        lines += ["", "VOLUME-WIDE QUEUE ROWS NOT DROPPED OR INCLUDED IN THIS CHAPTER BATCH"]
        for row in volume_wide:
            lines.append("- %s: %s; %s" %
                         (row["story_id"], row["carrier"], row["evidence"]))
    lines += [
        "",
        "CHAPTER REGRESSION",
        "`python3 tools/next_work.py --status`",
        "`bash tools/run_all_gates.sh --no-write`",
        "`python3 tools/print_probe.py --book polity/book`",
        "",
        "BOOK ONLY",
        "Static content only. A former W7 teaching need may return only as a static sidebar, an Exam Trap comparison table, or a 4:3 Mains diagram sketch. No interaction or runtime content.",
        "",
        "DO NOT",
        DO_NOT,
        "",
        "STATE     implementor reports DEV_DONE for the batch; only Auditor 1 records ACCEPTED.",
    ]
    return "\n".join(lines), 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--ledger", default=next_work.DEFAULT_LEDGER)
    parser.add_argument("--story", default=None)
    parser.add_argument("--milestone", type=int, default=None,
                        help="generate one chapter batch from the ledger using its blueprint file map")
    parser.add_argument("--wave", default=None)
    parser.add_argument("--next", action="store_true", dest="take_next")
    parser.add_argument("--count", type=int, default=1)
    parser.add_argument("--root", default=None, help="the tree the commands run against")
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args(argv)

    rows = next_work.load(args.ledger)
    if args.milestone is not None:
        if args.story or args.wave:
            print("order_for: --milestone cannot be combined with --story or --wave", file=sys.stderr)
            return 2
        try:
            title, pages = chapter_milestone(args.milestone)
        except (OSError, ValueError) as error:
            print("order_for: %s" % error, file=sys.stderr)
            return 2
        ready_rows = next_work.ready(rows)
        blocked_rows = [row for row in rows
                        if row["status"] == next_work.OPEN and row.get("blocked_by")]
        text, code = render_milestone(args.milestone, title, pages,
                                      ready_rows, blocked_rows, args.root)
        if code:
            print("order_for: no ready story in chapter %02d" % args.milestone,
                  file=sys.stderr)
            return code
        if args.as_json:
            print(json.dumps({"chapter": args.milestone, "title": title,
                              "pages": pages,
                              "stories": interleave_d6([row for row in ready_rows
                                                           if row["page"] in pages],
                                                          args.root)[0],
                              "blocked": [row for row in blocked_rows if row["page"] in pages]},
                             indent=2, sort_keys=True))
        else:
            print(text)
        return 0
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
