#!/usr/bin/env python3
"""Build the station level mathematics duty register for Polity.

Auditor 1, prompt 01, section 4.2. Every station gets a row. Where the station
carries a countable rule, the row states the duty: rule, symbols, derivation,
worked example, examination use, limit, common error, all as obligations. Where
it does not, the row records the reason in the station's own words.

    python3 tools/build_math_duty.py --root /tmp/a1 --out polity/audit/MATH-DUTY-01.tsv
    python3 tools/build_math_duty.py --root /tmp/a1 --check polity/audit/MATH-DUTY-01.tsv

The register states duties and never claims work. A filled duty is written by
the station author with a source; this tool only decides where the duty falls.

Exit 0 written or current, 1 drift, 2 unreadable tree.
"""
import argparse
import glob
import hashlib
import importlib.util
import os
import re
import sys

HEADERS = ["page", "station", "station_title", "duty", "rule_in_words", "symbols",
           "derivation", "worked_example", "exam_use", "limit", "common_error",
           "carrier_today", "status", "reason"]

DUTY_TEXT = {
    "majority": ("state which base the majority counts: present and voting, all then members, or all sanctioned seats",
                 "S, V, T for sanctioned, present and voting, then in office; the count as ceil(base/2)+1 where the article reads more than half",
                 "show every count against all three bases for the same House",
                 "the 543 seat House with 3 vacancies and 400 present and voting",
                 "a statement question that offers a count against the wrong base",
                 "counting a special majority on members present and voting"),
    "quorum": ("state the fraction and the base the quorum is counted against",
               "one tenth of the total membership of the House, per Article 100(3)",
               "one division of the base by ten and the rounding rule",
               "a House of 245 with 20 members present",
               "a question on whether proceedings without quorum are void",
               "counting the quorum on members present and voting"),
    "seat share and reservation": ("state the proportion, its base and the rounding direction",
                                   "share = reserved or allotted seats divided by total seats",
                                   "seat allotment worked from the population figure the Act names",
                                   "the scheduled area or the 84 seat allocation in a worked line",
                                   "an arithmetic item that offers the wrong denominator",
                                   "rounding a seat share upward when the statute rounds down"),
    "money share": ("state the share, the pool it is taken from and the body that fixes it",
                    "share of the divisible pool, with the vertical and horizontal split kept apart",
                    "one worked split of a named pool between two States",
                    "a Finance Commission recommendation applied to an assumed pool",
                    "a statement that confuses the vertical share with a State share",
                    "taking the share of gross revenue instead of the divisible pool"),
    "tenure and clock": ("state the term, the start of the clock and the exception that shortens it",
                        "term in years, extension in months, and the body that extends it",
                        "a date of entry into office, the term, and the earliest date of exit",
                        "a Governor, a Chief Election Commissioner or an emergency resolution",
                        "a question on continuance after the term ends",
                        "counting the term from appointment instead of from entry into office"),
    "composition ratio": ("state the cap, the authority that fixes it and the minimum that must sit",
                          "strength N, quorum or bench b, and the ratio between them",
                          "one bench or commission worked from its sanction strength",
                          "a bench of a named strength and the number that must hear",
                          "a question that offers an unlimited strength",
                          "reading a ceiling as a fixed number"),
    "election counting": ("state the counting rule and the value of a vote under it",
                          "quota = floor(valid votes / (seats + 1)) + 1 under a single transferable vote",
                          "a worked count with a surplus transfer",
                          "a Rajya Sabha or a President election count",
                          "an item that treats a single transferable vote as first past the post",
                          "counting the quota on votes polled instead of valid votes"),
}


def load_audit(tools_dir):
    path = os.path.join(tools_dir, "representation_audit.py")
    spec = importlib.util.spec_from_file_location("representation_audit", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def build(root, tools_dir):
    module = load_audit(tools_dir)
    book = os.path.join(root, "polity", "book")
    if not os.path.isdir(book):
        print("math_duty: no polity/book under %s" % root, file=sys.stderr)
        sys.exit(2)
    rows = []
    for path in sorted(glob.glob(os.path.join(book, "*.html"))):
        name = os.path.basename(path)
        if name in ("index.html", "read.html"):
            continue
        with open(path, encoding="utf-8") as handle:
            source = handle.read()
        if "has moved" in source[:2000] and not module.STATION.search(source):
            continue
        for station, title, html in module.segments(source):
            if not station:
                continue
            text = module.strip(html)
            topics = module.arithmetic_duty(title, text)
            carrier = ("table" if "<table" in html else
                       "figure" if "<figure" in html else "prose")
            worked = module.has_worked_sum(text)
            if not topics:
                opened = " ".join(text.split()[:24])
                rows.append({
                    "page": name, "station": station, "station_title": title,
                    "duty": "NONE", "rule_in_words": "", "symbols": "",
                    "derivation": "", "worked_example": "", "exam_use": "",
                    "limit": "", "common_error": "", "carrier_today": carrier,
                    "status": "NOT APPLICABLE",
                    "reason": "no countable rule in the station: %s" % opened,
                })
                continue
            duty = topics[0]
            words, symbols, derivation, example, exam, error = DUTY_TEXT[duty]
            rows.append({
                "page": name, "station": station, "station_title": title,
                "duty": duty, "rule_in_words": words, "symbols": symbols,
                "derivation": derivation, "worked_example": example,
                "exam_use": exam, "limit": "", "common_error": error,
                "carrier_today": carrier,
                "status": "DEV_DONE" if worked else "OPEN",
                "reason": ("a worked sum is already on the page: %s" % worked) if worked
                          else "countable rule, no worked sum: the duty is unauthored",
            })
    return rows


def render(rows):
    lines = ["\t".join(HEADERS)]
    for row in rows:
        lines.append("\t".join(str(row[key]).replace("\t", " ").replace("\n", " ")
                              for key in HEADERS))
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", required=True)
    parser.add_argument("--out", default="polity/audit/MATH-DUTY-01.tsv")
    parser.add_argument("--check", default=None)
    args = parser.parse_args(argv)

    tools_dir = os.path.dirname(os.path.abspath(__file__))
    rows = build(args.root, tools_dir)
    body = render(rows)
    if args.check:
        if not os.path.isfile(args.check):
            print("math_duty: no register at %s" % args.check, file=sys.stderr)
            return 1
        with open(args.check, encoding="utf-8") as handle:
            if handle.read() == body:
                print("math_duty: register is current")
                return 0
        print("math_duty: register has DRIFTED from the book", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="") as handle:
        handle.write(body)
    open_rows = sum(1 for row in rows if row["status"] == "OPEN")
    na = sum(1 for row in rows if row["status"] == "NOT APPLICABLE")
    done = sum(1 for row in rows if row["status"] == "DEV_DONE")
    print("math_duty: %d stations, %d with an open duty, %d with a worked sum, %d not applicable, sha %s"
          % (len(rows), open_rows, done, na,
             hashlib.sha256(body.encode()).hexdigest()[:12]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
