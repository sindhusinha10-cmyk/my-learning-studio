#!/usr/bin/env python3
"""Representation census of the built Polity reader.

Auditor 1, prompt 01, section 4.1 and 4.2. This measures the surface a reader
actually opens, not the source fragments and not the figure tokens.

    python3 tools/representation_audit.py --root /tmp/a1
    python3 tools/representation_audit.py --root /tmp/a1 --json
    python3 tools/representation_audit.py --root /tmp/a1 --check RP05
    python3 tools/representation_audit.py --root /tmp/a1 --station s12-6

Exit codes:

    0   no findings for the checks that were run
    1   findings exist, and they are listed with page, station and evidence
    2   the tree cannot be read

Checks
------
RP01  a paragraph over the 45 word sentence ceiling
RP02  a teaching display with heavy prose and fewer than two semantic lists
RP03  a display whose enumerated prose has no table
RP04  a figure whose drawing is generic: no article, no number, or a label set
      reused verbatim by another station
RP05  a station with arithmetic structure and no worked sum
RP06  a long display with no trap, myth or correction marker anywhere
RP07  a display with no raster image on the built surface
RP08  a display with no semantic interactive element (details, button, input)
RP11  content behind a closed disclosure that no print path reopens, which loses
      the answer on paper while the count of controls looks healthier

Every finding names the page, the station, the measured count and a sample, so
no finding has to be taken on trust.
"""
import argparse
import collections
import glob
import json
import os
import re
import sys

SKIP = {"index.html", "read.html"}
CEILING = 45

STATION = re.compile(r'<h2 id="([^"]+)"[^>]*data-num="([^"]*)"[^>]*data-nav="([^"]*)"')
TAG = re.compile(r"<[^>]+>")
BLOCK = re.compile(r"<(p|ul|ol|table|figure|svg|details|button|input|canvas|img)\b", re.I)
ARTICLE = re.compile(r"\bArticles?\s+\d+[A-Za-z]?")
NUMERAL = re.compile(r"\d")
FRACTION = re.compile(r"\b\d+\s*/\s*\d+\b|\b(?:two|three|one|two-thirds|three-fourths|half|quarter)\b", re.I)
OPERATOR = re.compile(r"\b(?:needs?|works? out|gives?|divided|multiplied|each|per|therefore|hence|so)\b", re.I)
TRAP = re.compile(r"\b(?:myth|misconception|fact check|common error|correction|wrong statement|trap)\b", re.I)
TEXTLIKE = re.compile(r"<text\b[^>]*>(.*?)</text>", re.S)
DETAILS = re.compile(r"<details\b([^>]*)>", re.I)
WITHHELD = re.compile(r'data-print="\s*withheld\s*"', re.I)
PRINT_REOPEN = re.compile(r"beforeprint|@media\s+print[^{]*\{[^}]*details", re.I | re.S)

# stations whose subject carries a countable rule, mapped to the arithmetic duty
ARITHMETIC_TOPICS = [
    ("majority", r"(?:simple|effective|absolute|special|ordinary) majority|special resolution|majority of (?:the )?(?:total|all)"),
    ("quorum", r"\bquorum\b"),
    ("seat share and reservation", r"(?:seats?|reserved|reservation)\b.{0,60}(?:not (?:more|less) than|proportion|population|total)|delimitation"),
    ("money share", r"devolution|share of the (?:net )?proceeds|per ?cent of|percent of|grants? in aid"),
    ("tenure and clock", r"(?:shall )?(?:hold|continue in|remain in) office.{0,60}\d+ years|term of \d+ years|within \d+ (?:days|months|weeks)"),
    ("composition ratio", r"not (?:more|less) than \d+ (?:members|judges|persons)|strength of \d+|of the total (?:number of )?members"),
    ("election counting", r"single transferable vote|proportional representation|quota of votes|first past the post|count(?:ing)? of votes"),
]

# displays before the Constitution exists: an Article reference is anachronistic there
ARTICLE_EXEMPT = ("01a", "01b", "01c", "02", "03a", "03b", "03c")


def strip(html):
    text = re.sub(r"<(script|style)\b.*?</\1>", " ", html, flags=re.S | re.I)
    text = TAG.sub(" ", text)
    text = text.replace("&nbsp;", " ").replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    return re.sub(r"\s+", " ", text).strip()


def words(text):
    return len(text.split())


def segments(source):
    """Split a built page into (station id, station title, html) segments."""
    marks = list(STATION.finditer(source))
    out = []
    if not marks:
        return [("", "", source)]
    out.append(("", "(front matter)", source[:marks[0].start()]))
    for index, mark in enumerate(marks):
        end = marks[index + 1].start() if index + 1 < len(marks) else len(source)
        out.append((mark.group(1), mark.group(3), source[mark.start():end]))
    return out


def svg_profile(figure_html):
    """What a drawing asserts about itself, and whether that is station specific."""
    labels = []
    for chunk in TEXTLIKE.findall(figure_html):
        plain = strip(chunk)
        if plain:
            labels.append(plain)
    head = labels[0] if labels else ""
    body = labels[1:]
    body_text = " ".join(body)
    articles = sorted(set(ARTICLE.findall(body_text + " " + head)))
    numbers = sorted(set(re.findall(r"\b\d[\d,.]*\b", body_text)))
    return {
        "labels": len(labels),
        "title": head,
        "articles": articles,
        "numbers": numbers,
        "fingerprint": (__import__("hashlib").sha256(
            "|".join(sorted(set(body))).encode()).hexdigest()[:16]
            if len(set(body)) >= 3 else ""),
        "generic": bool(body) and not articles and len(numbers) < 2,
    }


def has_worked_sum(text):
    """A worked sum, strictly: one sentence that states a base, an operation and a result.

    The loose test that counted any sentence holding two numerals and the word
    "needs" reported 67 of 44 stations as already done, which is nonsense. This
    one requires an operation word or an equals sign beside the numerals, and
    the sentence is printed in the finding so the reader can judge it.
    """
    strict = re.compile(r"(?:=|\u00f7|\u00d7|divided by|multiplied by|works out|so it needs|"
                        r"that is \d|which is \d|needs \d)", re.I)
    for sentence in re.split(r"(?<=[.;])\s+", text):
        numerals = re.findall(r"\b\d[\d,]*\b", sentence)
        if len(numerals) >= 2 and strict.search(sentence):
            return sentence.strip()[:220]
    return ""


def arithmetic_duty(title, text):
    topics = []
    blob = (title + " " + text).lower()
    for name, pattern in ARITHMETIC_TOPICS:
        if re.search(pattern, blob):
            topics.append(name)
    return topics


def audit(root):
    book = os.path.join(root, "polity", "book")
    if not os.path.isdir(book):
        print("representation_audit: no polity/book under %s" % root, file=sys.stderr)
        sys.exit(2)
    pages = []
    for path in sorted(glob.glob(os.path.join(book, "*.html"))):
        name = os.path.basename(path)
        if name in SKIP:
            continue
        with open(path, encoding="utf-8") as handle:
            source = handle.read()
        if "has moved" in source[:2000] and not STATION.search(source):
            continue  # a redirect stub is not a display
        pages.append((name, source))
    if not pages:
        print("representation_audit: no teaching displays under %s" % book, file=sys.stderr)
        sys.exit(2)

    findings = collections.defaultdict(list)
    displays = []
    fingerprints = collections.defaultdict(list)

    for name, source in pages:
        segs = segments(source)
        paras_all = [strip(m.group(0)) for m in re.finditer(r"<p\b.*?</p>", source, re.S)]
        body = " ".join(paras_all)
        lists = len(re.findall(r"<ul\b", source, re.I))
        ollists = len(re.findall(r"<ol\b", source, re.I))
        tables = len(re.findall(r"<table\b", source, re.I))
        figures = re.findall(r"<figure\b.*?</figure>", source, re.S)
        rasters = len(re.findall(r"<img\b", source, re.I))
        svgs = len(re.findall(r"<svg\b", source, re.I))
        details = len(re.findall(r"<details\b", source, re.I))
        buttons = len(re.findall(r"<button\b|<input\b|<canvas\b", source, re.I))
        long_paras = [p for p in paras_all if words(p) > CEILING]
        lengths = sorted(words(p) for p in paras_all)
        median = lengths[len(lengths) // 2] if lengths else 0

        display = {
            "page": name,
            "words": words(body),
            "paragraphs": len(paras_all),
            "median_paragraph_words": median,
            "longest_paragraph_words": lengths[-1] if lengths else 0,
            "over_ceiling": len(long_paras),
            "ul": lists,
            "ol": ollists,
            "tables": tables,
            "figures": len(figures),
            "svg": svgs,
            "raster": rasters,
            "details": details,
            "controls": buttons,
            "worked_sums": len([s for s in re.split(r"(?<=[.;])\s+", body) if has_worked_sum(s)]),
            "stations": len([s for s in segs if s[0]]),
        }
        displays.append(display)

        if long_paras:
            # a long paragraph belongs to a station, and the unit of work is the
            # station, so every RP01 finding names the station it sits under. A
            # page with no station markup keeps one page level finding per para.
            if not any(mark[0] for mark in segs):
                for para in long_paras:
                    findings["RP01"].append({"page": name, "station": "", "words": words(para),
                                             "sample": para[:150]})
            for station, title, html in segs:
                for match in re.finditer(r"<p\b.*?</p>", html, re.S):
                    para = strip(match.group(0))
                    if words(para) > CEILING:
                        findings["RP01"].append({"page": name, "station": station,
                                                 "station_title": title,
                                                 "words": words(para),
                                                 "sample": para[:150]})
        if display["words"] >= 800 and lists + ollists < 2:
            findings["RP02"].append({"page": name, "paragraphs": display["paragraphs"],
                                     "lists": lists + ollists,
                                     "evidence": "long prose and no semantic list structure"})
        if display["words"] >= 800 and tables == 0:
            findings["RP03"].append({"page": name, "paragraphs": display["paragraphs"],
                                     "tables": 0})
        closed = [tag for tag in DETAILS.findall(source)
                  if "open" not in tag.split() and not WITHHELD.search(tag)]
        if closed and not PRINT_REOPEN.search(source):
            findings["RP11"].append({
                "page": name, "closed_details": len(closed),
                "evidence": ("content behind a closed disclosure, and no print path reopens it: "
                             "the paper copy loses this text"),
            })
        if display["details"] + display["controls"] == 0:
            findings["RP08"].append({"page": name,
                                     "evidence": "no details, button, input or canvas"})
        if rasters == 0:
            findings["RP07"].append({"page": name, "evidence": "no img on the built page"})
        if display["words"] >= 1500 and not TRAP.search(body):
            findings["RP06"].append({"page": name, "words": display["words"],
                                     "trap_markers": 0})

        for index, (station, title, html) in enumerate(segs):
            if not station:
                continue
            text = strip(html)
            station_figures = re.findall(r"<figure\b.*?</figure>", html, re.S)
            exempt = name.startswith(ARTICLE_EXEMPT)
            for figure in station_figures:
                profile = svg_profile(figure)
                if not profile["labels"]:
                    continue
                fingerprints[profile["fingerprint"]].append("%s %s" % (name, station))
                if profile["labels"] <= 6:
                    findings["RP09"].append({"page": name, "station": station,
                                             "station_title": title,
                                             "labels": profile["labels"],
                                             "evidence": "six labels or fewer: a titled box"})
                if profile["generic"] and not exempt:
                    findings["RP04"].append({
                        "page": name, "station": station, "station_title": title,
                        "labels": profile["labels"], "articles": profile["articles"],
                        "numbers": profile["numbers"], "title": profile["title"][:90],
                    })
            topics = arithmetic_duty(title, text)
            if topics and not has_worked_sum(text):
                findings["RP05"].append({"page": name, "station": station,
                                         "station_title": title,
                                         "topics": topics,
                                         "digits": len(re.findall(r"\d", text)),
                                         "evidence": "countable rule, no worked sum"})

    for key, where in fingerprints.items():
        if len(set(where)) > 1 and key:
            findings["RP04"].append({"page": where[0].split()[0],
                                     "station": where[0].split()[1],
                                     "reused_by": sorted(set(where)),
                                     "title": "(label set reused verbatim)"})

    return displays, findings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", required=True)
    parser.add_argument("--json", action="store_true", dest="as_json")
    parser.add_argument("--check", default=None)
    parser.add_argument("--station", default=None)
    parser.add_argument("--page", default=None,
                        help="restrict findings to one built page, for a story's acceptance command")
    parser.add_argument("--sample", type=int, default=5)
    args = parser.parse_args(argv)

    displays, findings = audit(args.root)
    totals = {code: len(items) for code, items in sorted(findings.items())}

    if args.station:
        codes = [args.check] if args.check else sorted(findings)
        hits = [(code, item) for code in codes for item in findings.get(code, [])
                if item.get("station") == args.station]
        if args.as_json:
            print(json.dumps([dict(item, check=code) for code, item in hits],
                             indent=2, sort_keys=True))
        else:
            print("representation_audit: %d finding(s) on %s"
                  % (len(hits), args.station))
            for code, item in hits[:args.sample * 4]:
                head = "  %-5s %s" % (code, item.get("page", ""))
                for key in ("words", "labels", "digits"):
                    if key in item:
                        head += "  %s=%s" % (key, item[key])
                tail = item.get("sample") or item.get("evidence") or ""
                print("%s  %s" % (head, str(tail)[:100]))
        return 1 if hits else 0

    if args.check:
        items = findings.get(args.check, [])
        if args.page:
            items = [item for item in items if item.get("page") == args.page]
        if args.as_json:
            print(json.dumps({"check": args.check, "findings": items}, indent=2,
                             sort_keys=True))
        else:
            print("representation_audit: %s, %d finding(s)" % (args.check, len(items)))
            for item in items[:args.sample]:
                if args.page:
                    print("  %s" % json.dumps(item, sort_keys=True)[:2000])
                    continue
                head = "  %s" % item.get("page", "")
                if item.get("station"):
                    head += " %s" % item["station"]
                for key in ("words", "over_ceiling", "closed_details", "labels", "digits"):
                    if key in item:
                        head += "  %s=%s" % (key, item[key])
                tail = (item.get("sample") or item.get("evidence") or item.get("title") or "")
                print("%s  %s" % (head, str(tail)[:110]))
        return 1 if items else 0

    if args.as_json:
        print(json.dumps({"displays": displays, "totals": totals,
                          "findings": findings}, indent=2, sort_keys=True))
        return 1 if totals else 0

    grand = {
        "displays": len(displays),
        "words": sum(d["words"] for d in displays),
        "paragraphs": sum(d["paragraphs"] for d in displays),
        "over_ceiling": sum(d["over_ceiling"] for d in displays),
        "ul": sum(d["ul"] for d in displays),
        "ol": sum(d["ol"] for d in displays),
        "tables": sum(d["tables"] for d in displays),
        "figures": sum(d["figures"] for d in displays),
        "svg": sum(d["svg"] for d in displays),
        "raster": sum(d["raster"] for d in displays),
        "details": sum(d["details"] for d in displays),
        "controls": sum(d["controls"] for d in displays),
        "stations": sum(d["stations"] for d in displays),
    }
    print("representation_audit: %d displays, %d words, %d paragraphs (%d over %d words)"
          % (grand["displays"], grand["words"], grand["paragraphs"],
             grand["over_ceiling"], CEILING))
    print("  lists: ul %d, ol %d   tables %d   figures %d (svg %d, raster %d)"
          % (grand["ul"], grand["ol"], grand["tables"], grand["figures"],
             grand["svg"], grand["raster"]))
    print("  interactive: details %d, controls %d   stations %d"
          % (grand["details"], grand["controls"], grand["stations"]))
    print()
    print("%-42s %6s %5s %5s %4s %4s %4s %3s %3s %s"
          % ("page", "words", "paras", "over", "ul", "ol", "tab", "fig", "img", "stns"))
    for display in sorted(displays, key=lambda d: -d["over_ceiling"]):
        print("%-42s %6d %5d %5d %4d %4d %4d %3d %3d %d"
              % (display["page"][:42], display["words"], display["paragraphs"],
                 display["over_ceiling"], display["ul"], display["ol"],
                 display["tables"], display["figures"], display["raster"],
                 display["stations"]))
    print()
    print("findings by check")
    for code, count in totals.items():
        print("  %-5s %4d" % (code, count))
    print()
    print("VERDICT: %s" % ("clean" if not totals else "findings, exit 1"))
    return 1 if totals else 0


if __name__ == "__main__":
    sys.exit(main())
