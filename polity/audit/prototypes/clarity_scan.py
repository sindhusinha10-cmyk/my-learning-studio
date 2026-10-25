#!/usr/bin/env python3
"""Chapter 02 clarity scan (prototype, Second Auditor).

Usage:
  python3 polity/audit/prototypes/clarity_scan.py [ROOT] [--csv PATH]

ROOT is a repository tree (default: repository root inferred from this
script). The four Chapter 02 production files are scanned:

  polity/02-making-of-constitution.html
  polity/03a-the-assembly.html
  polity/03b-the-charges.html
  polity/03c-the-legacy.html

Flag classes (a flag is one defect instance):
  SENT45     a prose sentence longer than 45 words
  PARA90     a prose paragraph longer than 90 words
  INVENTORY  a sentence of 30 or more words carrying 5 or more commas
             (a list of names or items stored inside prose)
  UNGLOSS    first use of a tracked technical term inside a station
             with no bracketed gloss in the 90 characters after it
  DASH       one em dash (U+2014) or en dash (U+2013) codepoint
  ATTRIB     one third party coaching attribution string

PARA45 (paragraphs over 45 words) is reported as a distribution measure
and is not counted in the flag total, because the brief treats it as the
representation backlog rather than a sentence defect.

Only <main> prose paragraphs (<p>) are measured for SENT45, PARA90 and
INVENTORY. Figure captions, tables, navigation and SVG text are excluded
from sentence measurement and included in DASH and ATTRIB scanning.
"""
import csv
import html
import os
import re
import sys

CH02_FILES = (
    "polity/02-making-of-constitution.html",
    "polity/03a-the-assembly.html",
    "polity/03b-the-charges.html",
    "polity/03c-the-legacy.html",
)

JARGON = (
    "Dominion Legislature", "Dominion Status", "Provisional Parliament",
    "Paramountcy", "Communal Award", "Separate Electorates",
    "Single Transferable Vote", "Proportional Representation",
    "Objectives Resolution", "Drafting Committee", "Constituent Assembly",
    "Adult Suffrage", "Adult Franchise", "Judicial Review",
    "Directive Principles", "Fundamental Rights", "Preventive Detention",
    "Due Process", "Procedure Established by Law", "Constituent Body",
    "Sovereign Body", "Advisory Committee", "Electoral College",
    "Princely States", "Instrument of Accession",
)

BANNED = (
    "studyiq", "bookstawa", "youtube", "unacademy", "byju",
    "vision ias", "drishti ias", "khan sir", "physics wallah",
)

WORD_RE = re.compile(r"[A-Za-z0-9]+(?:['/-][A-Za-z0-9]+)*")


def words(text):
    return WORD_RE.findall(text)


def visible(fragment):
    fragment = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", fragment,
                      flags=re.S | re.I)
    fragment = re.sub(r"<[^>]+>", " ", fragment)
    return re.sub(r"\s+", " ", html.unescape(fragment)).strip()


def line_of(raw, pos):
    return raw.count("\n", 0, pos) + 1


def station_map(raw):
    """Return list of (start_pos, station_id) from h2 anchors."""
    out = []
    for m in re.finditer(r'<h2[^>]*\sid="(s[^"]+)"', raw):
        out.append((m.start(), m.group(1)))
    return out


def station_at(stations, pos):
    current = "(front matter)"
    for start, sid in stations:
        if start <= pos:
            current = sid
        else:
            break
    return current


def sentences(text):
    parts = re.split(r"(?<=[.!?])\s+", text)
    return [p.strip() for p in parts if p.strip()]


def scan_file(path, rel):
    raw = open(path, encoding="utf-8").read()
    stations = station_map(raw)
    rows = []          # flag rows for csv
    counts = {"SENT45": 0, "PARA90": 0, "INVENTORY": 0, "UNGLOSS": 0,
              "DASH": 0, "ATTRIB": 0}
    para_lens = []

    main_m = re.search(r"<main[^>]*>(.*)</main>", raw, flags=re.S | re.I)
    main = main_m.group(1) if main_m else raw
    main_off = main_m.start(1) if main_m else 0
    # Blank figures and tables before paragraph measurement. The blank
    # keeps the same length (newlines preserved) so that offsets still
    # map to true line numbers and stations in the raw file.
    def _blank(m):
        return "".join("\n" if c == "\n" else " " for c in m.group(0))

    prose = re.sub(r"<figure[^>]*>.*?</figure>", _blank, main,
                   flags=re.S | re.I)
    prose = re.sub(r"<table[^>]*>.*?</table>", _blank, prose,
                   flags=re.S | re.I)

    glossed_seen = set()
    # Strict <p> match: a loose "<p[^>]*>" also matches SVG <path>
    # elements and inflates paragraph lengths with figure text.
    for pm in re.finditer(r"<p(?:\s[^>]*)?>(.*?)</p>", prose,
                          flags=re.S | re.I):
        pos = main_off + pm.start()
        line = line_of(raw, pos)
        sid = station_at(stations, pos)
        text = visible(pm.group(1))
        pw = words(text)
        para_lens.append(len(pw))
        if len(pw) > 90:
            counts["PARA90"] += 1
            rows.append((rel, line, sid, "PARA90", len(pw), text[:110]))
        for sent in sentences(text):
            sw = words(sent)
            if len(sw) > 45:
                counts["SENT45"] += 1
                rows.append((rel, line, sid, "SENT45", len(sw), sent[:110]))
            if len(sw) >= 30 and sent.count(",") >= 5:
                counts["INVENTORY"] += 1
                rows.append((rel, line, sid, "INVENTORY", len(sw),
                             sent[:110]))
        for term in JARGON:
            key = (sid, term.lower())
            if key in glossed_seen:
                continue
            tm = re.search(re.escape(term), text, flags=re.I)
            if not tm:
                continue
            glossed_seen.add(key)
            tail = text[tm.end():tm.end() + 90]
            if not re.search(r"[\(\[]", tail):
                counts["UNGLOSS"] += 1
                rows.append((rel, line, sid, "UNGLOSS:" + term, 0,
                             text[max(0, tm.start() - 30):tm.end() + 60]))

    for codepoint, name in (("\u2014", "em dash U+2014"),
                            ("\u2013", "en dash U+2013")):
        for dm in re.finditer(re.escape(codepoint), raw):
            counts["DASH"] += 1
            rows.append((rel, line_of(raw, dm.start()),
                         station_at(stations, dm.start()), "DASH:" + name,
                         0, raw[max(0, dm.start() - 40):dm.start() + 40]))
    low = raw.lower()
    for term in BANNED:
        for bm in re.finditer(re.escape(term), low):
            counts["ATTRIB"] += 1
            rows.append((rel, line_of(raw, bm.start()),
                         station_at(stations, bm.start()), "ATTRIB:" + term,
                         0, raw[max(0, bm.start() - 40):bm.start() + 60]))

    stats = {
        "paragraphs": len(para_lens),
        "para_over_45": sum(1 for n in para_lens if n > 45),
        "para_over_90": sum(1 for n in para_lens if n > 90),
        "max_para_words": max(para_lens) if para_lens else 0,
        "svg": raw.count("<svg"),
        "tables": raw.count("<table"),
        "stations": len(stations),
    }
    return counts, stats, rows


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    csv_path = None
    if "--csv" in argv:
        csv_path = argv[argv.index("--csv") + 1]
    if args:
        root = args[0]
    else:
        root = os.path.abspath(os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
    total = {"SENT45": 0, "PARA90": 0, "INVENTORY": 0, "UNGLOSS": 0,
             "DASH": 0, "ATTRIB": 0}
    tot_stats = {"paragraphs": 0, "para_over_45": 0, "para_over_90": 0,
                 "svg": 0, "tables": 0, "stations": 0}
    all_rows = []
    print("Chapter 02 clarity scan")
    print("Root: " + root)
    for rel in CH02_FILES:
        path = os.path.join(root, rel)
        if not os.path.exists(path):
            print("MISSING: " + rel)
            continue
        counts, stats, rows = scan_file(path, rel)
        all_rows.extend(rows)
        for k in total:
            total[k] += counts[k]
        for k in tot_stats:
            tot_stats[k] += stats[k]
        print("\n" + rel)
        print("  stations=%d svg=%d tables=%d paragraphs=%d "
              "para>45=%d para>90=%d max_para_words=%d"
              % (stats["stations"], stats["svg"], stats["tables"],
                 stats["paragraphs"], stats["para_over_45"],
                 stats["para_over_90"], stats["max_para_words"]))
        print("  SENT45=%d PARA90=%d INVENTORY=%d UNGLOSS=%d DASH=%d "
              "ATTRIB=%d" % (counts["SENT45"], counts["PARA90"],
                             counts["INVENTORY"], counts["UNGLOSS"],
                             counts["DASH"], counts["ATTRIB"]))
    flags = sum(total.values())
    print("\nTOTAL Chapter 02")
    print("  stations=%d svg=%d tables=%d paragraphs=%d para>45=%d "
          "para>90=%d" % (tot_stats["stations"], tot_stats["svg"],
                          tot_stats["tables"], tot_stats["paragraphs"],
                          tot_stats["para_over_45"],
                          tot_stats["para_over_90"]))
    print("  SENT45=%d PARA90=%d INVENTORY=%d UNGLOSS=%d DASH=%d ATTRIB=%d"
          % (total["SENT45"], total["PARA90"], total["INVENTORY"],
             total["UNGLOSS"], total["DASH"], total["ATTRIB"]))
    print("  CLARITY FLAGS TOTAL = %d" % flags)
    if csv_path:
        with open(csv_path, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(("file", "line", "station", "flag", "words",
                        "excerpt"))
            w.writerows(all_rows)
        print("  Wrote " + csv_path + " (" + str(len(all_rows)) + " rows)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
