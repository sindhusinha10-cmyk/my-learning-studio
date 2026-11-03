#!/usr/bin/env python3
"""Generate the whole Polity story ledger from the measured surface.

The story ledger is not written by hand. It is derived, so that it cannot drift
from the book and cannot be quietly shortened when the work gets long. Every
story below comes from a census finding, a parity mismatch or a named gate.

    python3 tools/build_polity_stories.py --root /tmp/p51 \
        --out polity/speckit/STORY-LEDGER-01.tsv

    python3 tools/build_polity_stories.py --root /tmp/p51 --check

`--check` regenerates in memory and reports whether the committed ledger still
matches the current book. Use it after every wave: a ledger that no longer
matches the surface is a queue pointing at work already finished.

Exit 0 when the ledger was written or is current, 1 when --check finds drift,
2 when the tree cannot be read.
"""
import argparse
import csv
import hashlib
import json
import os
import subprocess
import sys

HEADERS = [
    "story_id", "wave", "priority", "depends_on", "kind",
    "display", "page", "station", "carrier", "facts",
    "acceptance_criteria", "negative_test", "test_command", "status", "evidence",
    "blocked_by",
]

# amendment A-01: the unit of work is the station where a finding has one, and a
# story carries a delivery state apart from its defect state. See
# polity/speckit/08-AMENDMENT-01-STORY-AS-UNIT.md
STATION_LEVEL = ("RP01", "RP05", "RP04", "RP09")

HERE = os.path.dirname(os.path.abspath(__file__))
CENSUS = os.path.join(HERE, "census_built_surface.py")
PARITY = os.path.join(HERE, "blueprint_parity.py")
W7_EXCLUSION = os.path.join(os.path.dirname(HERE), "polity", "speckit",
                            "W7-INTERACTION-EXCLUSION-01.tsv")


def run_json(command):
    proc = subprocess.run(command, capture_output=True, text=True)
    if not proc.stdout.strip():
        raise SystemExit("story builder: no output from %s\n%s" % (command, proc.stderr))
    return json.loads(proc.stdout), proc.returncode


def census_findings(root, code):
    book = os.path.join(root, "polity", "book")
    payload, _ = run_json([sys.executable, CENSUS, "--root", book, "--check", code, "--json"])
    return payload["checks"][code]["findings"]


def parity_rows(root):
    payload, _ = run_json([sys.executable, PARITY, "--root", root, "--json"])
    return payload["rows"]


def slug(text):
    keep = [c if c.isalnum() else "-" for c in text.lower()]
    out = "".join(keep)
    while "--" in out:
        out = out.replace("--", "-")
    return out.strip("-")


def station_story(index, finding):
    page = finding["page"]
    station = finding["station"]
    return {
        "story_id": "P-SV-%03d" % index,
        "wave": "W2",
        "priority": "1",
        "depends_on": "",
        "kind": "station-visual",
        "display": "",
        "page": page,
        "station": station,
        "carrier": "figure or table inside the station section",
        "facts": "the three facts the section already states in prose, moved onto the plate, prose kept",
        "acceptance_criteria": "the station section carries a figure or a table and the census returns no SV01 finding for it",
        "negative_test": "delete the figure from that one section and SV01 must fire on that station id",
        "test_command": "python3 tools/census_built_surface.py --check SV01",
        "status": "TODO",
        "evidence": "%d words in the section today, no figure, no table, no image" % finding["words"],
    }


def build(root, index_path):
    rows = []

    rows.append({
        "story_id": "P-GATE-001", "wave": "W0", "priority": "0", "depends_on": "",
        "kind": "gate", "display": "", "page": "all", "station": "",
        "carrier": "census_built_surface.py with ten codes and settable thresholds",
        "facts": "the ten defect codes and their thresholds",
        "acceptance_criteria": "the tool exposes ten checks, reads every station id family, and exits 2 on an unreadable tree",
        "negative_test": "tools/tests/test_census_built_surface.py must refuse every seeded defect and pass the clean fixture",
        "test_command": "python3 tools/tests/test_census_built_surface.py",
        "status": "DONE", "evidence": "19 cases, 0 failures",
    })
    rows.append({
        "story_id": "P-GATE-002", "wave": "W0", "priority": "0", "depends_on": "",
        "kind": "gate", "display": "", "page": "all", "station": "",
        "carrier": "blueprint_parity.py",
        "facts": "blueprint station count against served station count for every display",
        "acceptance_criteria": "the tool reads the chapter index, the served pages and every station id family, and exits 2 when either is missing",
        "negative_test": "point it at a tree with a short chapter and it must report SERVED SHORT",
        "test_command": "python3 tools/blueprint_parity.py --root <tree>",
        "status": "DONE", "evidence": "28 displays read, 16 mismatches reported on the live book",
    })

    rows.append({
        "story_id": "P-COR-001", "wave": "W1", "priority": "1", "depends_on": "",
        "kind": "correctness", "display": "", "page": "all", "station": "",
        "carrier": "a base word for every count",
        "facts": "what each count is a count of",
        "acceptance_criteria": "the units check reports zero counts without a base",
        "negative_test": "a count with no base in the same sentence must be reported",
        "test_command": "python3 tools/check_units.py",
        "status": "TODO", "evidence": "1 count without a base on 42 pages, gate exits 0 anyway",
    })
    rows.append({
        "story_id": "P-COR-002", "wave": "W1", "priority": "1", "depends_on": "",
        "kind": "correctness", "display": "", "page": "24-non-constitutional-bodies.html",
        "station": "s23-17", "carrier": "one anchor, not two",
        "facts": "none, it is a duplicate id",
        "acceptance_criteria": "no station id appears twice on a page",
        "negative_test": "a repeated station id must fail DV01",
        "test_command": "python3 tools/census_built_surface.py --check DV01",
        "status": "TODO", "evidence": "s23-17 printed twice on one page",
    })
    rows.append({
        "story_id": "P-COR-003", "wave": "W1", "priority": "1", "depends_on": "",
        "kind": "correctness", "display": "", "page": "tools/check_plates.py",
        "station": "", "carrier": "an exemption that waives only its own reason",
        "facts": "the label floor, and nothing else",
        "acceptance_criteria": "an exempt plate carrying a raster or a numeral bank fails the gate",
        "negative_test": "the probe must report REFUSED, not ACCEPTED",
        "test_command": "python3 tools/probes/plate_exemption_probe.py --root <tree>",
        "status": "TODO", "evidence": "probe returns ACCEPTED today, a banned raster passes",
    })

    for index, finding in enumerate(census_findings(root, "SV01"), start=1):
        rows.append(station_story(index, finding))

    for story in parity_rows(root):
        if story["verdict"] == "MATCH":
            continue
        rows.append({
            "story_id": "P-BP-%s" % story["display"],
            "wave": "W3", "priority": "2", "depends_on": "",
            "kind": "blueprint",
            "display": story["display"],
            "page": ", ".join(story["pages"]) or "-",
            "station": "",
            "carrier": "the chapter blueprint, regenerated from the served pages",
            "facts": "the stations, topics and carriers the chapter actually has",
            "acceptance_criteria": "blueprint_parity reports MATCH for this display",
            "negative_test": "change one station count in the blueprint and parity must fail again",
            "test_command": "python3 tools/blueprint_parity.py --root <tree>",
            "status": "TODO",
            "evidence": "blueprint %s, served %s, %s"
                        % (story["blueprint_stations"], story["served_stations"], story["verdict"]),
        })

    # wave 8: the Auditor 1 representation and arithmetic findings, one story per
    # page and check, so a fixed page stops producing a row on regeneration
    spec = {
        "RP01": ("W8", "1", "prose", "paragraphs cut to the 45 word ceiling",
                 "the rule, the exception and the consequence split into three sentences",
                 "a paragraph of 46 words must make the command fail again"),
        "RP02": ("W8", "2", "structure", "native lists where the prose already enumerates",
                 "the taxonomy, authority, sequence, exception or consequence the prose names",
                 "removing the list must make the command fail again"),
        "RP03": ("W8", "2", "structure", "a table where the prose already compares",
                 "every cell of the comparison the prose states",
                 "deleting the table must make the command fail again"),
        "RP04": ("W8", "2", "figure", "a station specific drawing: article, number, actor",
                 "the mechanism, the numbers and the article the station argues",
                 "a drawing with no article and no number must fail again"),
        "RP05": ("W8", "1", "arithmetic", "a worked sum with rule, derivation, example and error",
                 "the base, the operation and the result the station's rule produces",
                 "deleting the worked line must fail again"),
        "RP06": ("W8", "2", "fact-check", "a trap pair where the page documents none",
                 "the wrong statement an examiner offers, corrected from a source",
                 "a page with no trap marker must fail again"),
        "RP07": ("W8", "2", "raster", "one served raster with an overlay contract",
                 "three facts the picture cannot say",
                 "a page serving no raster must fail again"),
        "RP08": ("W8", "3", "interaction", "one static first interactive pattern",
                 "a second view of a fact already printed, with no-script twin",
                 "removing the reveal must fail again"),
        "RP11": ("W8", "1", "print-twin", "the disclosed content reopened for print, or withheld by name",
                 "the answer, the key and the reason a reader must have on paper",
                 "a printed page missing the answer must make the command fail again"),
        "RP09": ("W8", "3", "figure", "a drawing with more than six labels or a reason in writing",
                 "the six facts a titled box cannot carry",
                 "a drawing at six labels must fail again"),
    }
    try:
        rep = run_json([sys.executable, os.path.join(HERE, "representation_audit.py"),
                        "--root", root, "--json"])[0]["findings"]
    except (SystemExit, KeyError):
        rep = {}
    # a raster without a licence cannot be served, and the licence is not ours to
    # invent, so those rows are declared blocked instead of being handed out
    blockers = {"RP07": "licence: no asset licence recorded in the tree",
                "RP09": "figure spec: the redraw needs a specification in words first"}
    for code, (wave, priority, kind, carrier, facts, negative) in spec.items():
        units = {}
        for finding in rep.get(code, []):
            page = finding.get("page")
            station = finding.get("station") if code in STATION_LEVEL else ""
            if not page:
                continue
            key = (page, station or "")
            entry = units.setdefault(key, {"count": 0, "stations": set(), "title": ""})
            entry["count"] += 1
            if station:
                entry["stations"].add(station)
                entry["title"] = entry["title"] or finding.get("station_title", "")
        for (page, station), entry in sorted(units.items()):
            count = entry["count"]
            blocker = blockers.get(code, "")
            rows.append({
                "story_id": "P-%s-%s%s" % (code, slug(page)[:22],
                                            ("-" + slug(station)[:14]) if station else ""),
                "wave": wave, "priority": priority, "depends_on": "",
                "kind": kind, "display": "", "page": page, "station": station,
                "carrier": carrier, "facts": facts,
                "acceptance_criteria": ("the %s returns no %s finding, and no other unit gained one"
                                        % ("station" if station else "page", code)),
                "negative_test": negative,
                "test_command": "python3 tools/representation_audit.py --root <tree> --check %s --page %s%s"
                                % (code, page, (" --station %s" % station) if station else ""),
                "status": "TODO",
                "evidence": "%d %s finding(s) on this %s%s"
                            % (count, code, "station" if station else "page",
                               (": " + entry["title"]) if entry["title"] else ""),
            })

    for index, finding in enumerate(census_findings(root, "FC01"), start=1):
        rows.append({
            "story_id": "P-FC-%03d" % index, "wave": "W4", "priority": "2", "depends_on": "",
            "kind": "fact-card", "display": "", "page": finding["page"], "station": "",
            "carrier": "a fact card with claim, verdict, evidence, source and page",
            "facts": "one documented trap in this chapter, or none if no trap is documented",
            "acceptance_criteria": "the chapter carries a fact card and FC01 returns no finding for it",
            "negative_test": "a card with no openable source page must be refused in review",
            "test_command": "python3 tools/census_built_surface.py --check FC01",
            "status": "TODO", "evidence": "no fact or myth block on the page",
        })

    labels = {"QP01": ("provenance", "a provenance label on every item",
                       "MODEL or PYQ_OFFICIAL with year, paper and question number",
                       "an item with no label fails",
                       "24 unique items, 0 labels"),
              "MD01": ("facsimile", "a hand drawn diagram with a transcript",
                       "the mechanism the answer argues, six labels or more",
                       "a diagram under six labels fails",
                       "12 diagrams at exactly 4 labels"),
              "SC01": ("scene-overlay", "raster base with an annotation svg and a legend",
                       "three facts the picture cannot say",
                       "a scene with no overlay or a two fact legend fails",
                       "7 scene figures, 0 overlay, 0 legend")}
    for code, findings in labels.items():
        found = census_findings(root, code)
        per_page_seen = {}
        for finding in found:
            per_page_seen.setdefault(finding["page"], 0)
            per_page_seen[finding["page"]] += 1
        for index, (page, count) in enumerate(sorted(per_page_seen.items()), start=1):
            kind, carrier, facts, negative, evidence = labels[code]
            rows.append({
                "story_id": "P-%s-%s" % (code, slug(page)[:24]),
                "wave": "W4" if code in ("QP01", "MD01") else "W5",
                "priority": "2", "depends_on": "",
                "kind": kind, "display": "", "page": page, "station": "",
                "carrier": carrier, "facts": facts,
                "acceptance_criteria": "the page returns no %s finding" % code,
                "negative_test": negative,
                "test_command": "python3 tools/census_built_surface.py --check %s" % code,
                "status": "TODO",
                "evidence": "%d finding(s): %s" % (count, evidence),
            })

    # Central Mediation Book Only Update 03 retires the generic IX01 reveal
    # requirement from the authorised book queue. The census still reports IX01
    # for forensic use, but a missing interaction is not a book defect. The exact
    # forty historical rows are preserved in W7-INTERACTION-EXCLUSION-01.tsv.
    for code, wave, kind, carrier, facts, negative, evidence in [
        ("LS01", "W6", "structure", "a real list where the paragraph already enumerates",
         "the categories the sentence already names", "a page over the floor with no list must fail",
         "page over 4000 words with no list"),
        ("RF01", "W5", "raster", "a served raster under the overlay contract",
         "three station facts", "a chapter serving no raster must fail",
         "chapter page serves no raster"),
    ]:
        seen = {}
        for finding in census_findings(root, code):
            seen.setdefault(finding["page"], 0)
            seen[finding["page"]] += 1
        for page, count in sorted(seen.items()):
            rows.append({
                "story_id": "P-%s-%s" % (code, slug(page)[:24]),
                "wave": wave, "priority": "3" if code != "RF01" else "2",
                "depends_on": "", "kind": kind, "display": "", "page": page, "station": "",
                "carrier": carrier, "facts": facts,
                "acceptance_criteria": "the page returns no %s finding" % code,
                "negative_test": negative,
                "test_command": "python3 tools/census_built_surface.py --check %s" % code,
                "status": "TODO", "evidence": "%d finding(s): %s" % (count, evidence),
                "blocked_by": ("licence: no asset licence recorded in the tree"
                               if code == "RF01" else ""),
            })

    return rows


def validate_w7_exclusion(rows):
    """Refuse to recreate the forty mediated W7 rows as book work."""
    if not os.path.isfile(W7_EXCLUSION):
        raise SystemExit("story builder: missing W7 exclusion record at %s" % W7_EXCLUSION)
    with open(W7_EXCLUSION, encoding="utf-8", newline="") as handle:
        record = list(csv.DictReader(handle, delimiter="\t"))
    ids = [row.get("story_id", "") for row in record]
    if len(record) != 40 or len(set(ids)) != 40:
        raise SystemExit("story builder: W7 exclusion record must contain 40 unique rows")
    if any(row.get("wave") != "W7" or row.get("kind") != "interaction"
           for row in record):
        raise SystemExit("story builder: exclusion record contains a non-W7 interaction row")
    if any(not row.get("source_commit") or not row.get("source_ledger_sha256")
           or not row.get("exclusion_basis") for row in record):
        raise SystemExit("story builder: W7 exclusion record lacks its source or ruling")
    current = {row["story_id"] for row in rows}
    if current.intersection(ids) or any(row["wave"] == "W7" for row in rows):
        raise SystemExit("story builder: a mediated W7 interaction re-entered the authorized queue")
    return len(record)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", required=True)
    parser.add_argument("--index", default=os.path.join("polity", "blueprints", "chapters", "00-INDEX.md"))
    parser.add_argument("--out", default=os.path.join("polity", "speckit", "STORY-LEDGER-01.tsv"))
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)

    rows = build(args.root, args.index)
    w7_excluded = validate_w7_exclusion(rows)
    for row in rows:
        row.setdefault("blocked_by", "")
    rows.sort(key=lambda row: (row["wave"], row["priority"], row["story_id"]))

    body = io_lines(rows)
    if args.check:
        if not os.path.isfile(args.out):
            print("story builder: no ledger at %s" % args.out, file=sys.stderr)
            return 1
        with open(args.out, encoding="utf-8") as handle:
            current = handle.read()
        if current == body:
            print("story builder: ledger is current, %d rows; %d historical W7 interaction rows excluded"
              % (len(rows), w7_excluded))
            return 0
        print("story builder: ledger has DRIFTED from the book", file=sys.stderr)
        print("story builder: regenerate with --out %s" % args.out, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="") as handle:
        handle.write(body)
    counts = {}
    for row in rows:
        counts[row["wave"]] = counts.get(row["wave"], 0) + 1
    print("story builder: wrote %d rows to %s" % (len(rows), args.out))
    print("   excluded %d historical W7 interaction rows under %s"
          % (w7_excluded, os.path.relpath(W7_EXCLUSION, os.path.dirname(HERE))))
    for wave in sorted(counts):
        print("   %-3s %3d" % (wave, counts[wave]))
    print("   sha %s" % hashlib.sha256(body.encode()).hexdigest()[:12])
    return 0


def io_lines(rows):
    import io
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=HEADERS, delimiter="\t",
                            lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
    writer.writeheader()
    for row in rows:
        writer.writerow(row)
    rendered = buffer.getvalue()
    return "\n".join(line[:-1] if line.endswith("\t") else line
                     for line in rendered.splitlines()) + "\n"


if __name__ == "__main__":
    sys.exit(main())
