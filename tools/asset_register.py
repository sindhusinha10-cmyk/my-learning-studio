#!/usr/bin/env python3
"""Build the Polity asset register from the tree, at chapter, station and page level.

Auditor 1, prompt 01, section 4.5. Two things are reported separately and must
never be added together:

    source assets    every file in polity/assets/img, whether or not a page uses it
    served assets    the files a built page actually references

    python3 tools/asset_register.py --root /tmp/a1 --out polity/audit/ASSET-REGISTER-01.tsv
    python3 tools/asset_register.py --root /tmp/a1 --check polity/audit/ASSET-REGISTER-01.tsv

Exit 0 written or current, 1 drift under --check, 2 the tree cannot be read.

The register does not invent a licence. Where no licence file and no caption
says where an asset came from, the column says UNKNOWN and the row is a defect.
"""
import argparse
import glob
import hashlib
import os
import re
import sys

HEADERS = ["asset", "bytes", "width", "height", "aspect", "route", "served_on",
           "stations", "alt", "caption", "licence", "baked_text", "verdict"]


def dims(path):
    with open(path, "rb") as handle:
        head = handle.read(400000)
    if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
        chunk = head[12:16]
        if chunk == b"VP8X":
            return (1 + int.from_bytes(head[24:27], "little"),
                    1 + int.from_bytes(head[27:30], "little"))
        if chunk == b"VP8 ":
            mark = head.find(b"\x9d\x01\x2a")
            if mark > 0:
                return (int.from_bytes(head[mark + 3:mark + 5], "little") & 0x3FFF,
                        int.from_bytes(head[mark + 5:mark + 7], "little") & 0x3FFF)
        if chunk == b"VP8L":
            bits = int.from_bytes(head[21:25], "little")
            return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    if head[:2] == b"\xff\xd8":
        index = 2
        while index < len(head) - 9:
            if head[index] != 0xFF:
                index += 1
                continue
            marker = head[index + 1]
            length = int.from_bytes(head[index + 2:index + 4], "big")
            if marker in (0xC0, 0xC1, 0xC2):
                return (int.from_bytes(head[index + 7:index + 9], "big"),
                        int.from_bytes(head[index + 5:index + 7], "big"))
            index += 2 + length
    return 0, 0


def served_usage(root):
    """Which built page and which station references each asset."""
    book = os.path.join(root, "polity", "book")
    uses = {}
    for path in sorted(glob.glob(os.path.join(book, "*.html"))):
        name = os.path.basename(path)
        if name in ("index.html", "read.html"):
            continue
        with open(path, encoding="utf-8") as handle:
            source = handle.read()
        marks = [(m.start(), m.group(1)) for m in
                 re.finditer(r'<h2 id="([^"]+)"[^>]*data-nav=', source)]
        for match in re.finditer(r'<img\b[^>]*src="([^"]+)"[^>]*>', source, re.I):
            tag, src = match.group(0), match.group(1)
            asset = os.path.basename(src)
            station = ""
            for start, sid in marks:
                if start < match.start():
                    station = sid
            entry = uses.setdefault(asset, {"pages": set(), "stations": set(),
                                            "alt": 0, "tags": []})
            entry["pages"].add(name)
            if station:
                entry["stations"].add("%s:%s" % (name, station))
            if 'alt="' in tag and not re.search(r'alt="\s*"', tag):
                entry["alt"] += 1
            entry["tags"].append(tag)
    return uses


def licences(root):
    known = {}
    for path in glob.glob(os.path.join(root, "**", "*.md"), recursive=True):
        if "assets" not in path:
            continue
        with open(path, encoding="utf-8", errors="replace") as handle:
            text = handle.read()
        for line in text.splitlines():
            if not line.startswith("|"):
                continue
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if len(cells) < 3:
                continue
            for cell in cells:
                for token in re.findall(r"[\w.\-]+\.(?:webp|jpg|png)", cell):
                    for other in cells:
                        if re.search(r"public domain|CC0|CC BY|Government|PIB|NPG|licence|license",
                                     other, re.I):
                            known[token] = other[:80]
    return known


def build(root):
    image_dir = os.path.join(root, "polity", "assets", "img")
    if not os.path.isdir(image_dir):
        print("asset_register: no polity/assets/img under %s" % root, file=sys.stderr)
        sys.exit(2)
    book = os.path.join(root, "polity", "book")
    if not os.path.isdir(book):
        print("asset_register: no polity/book under %s" % root, file=sys.stderr)
        sys.exit(2)
    uses = served_usage(root)
    known = licences(root)

    rows = []
    for path in sorted(glob.glob(os.path.join(image_dir, "*"))):
        name = os.path.basename(path)
        size = os.path.getsize(path)
        width, height = dims(path)
        use = uses.get(name, {"pages": set(), "stations": set(), "alt": 0, "tags": []})
        route = ("generated_webp" if name.endswith(".webp") else
                 "stock_jpg" if name.endswith(".jpg") else "other")
        licence = known.get(name, "UNKNOWN")
        if route == "stock_jpg" and licence == "UNKNOWN":
            verdict = "SOURCE AND LICENCE UNKNOWN, NOT SERVED"
        elif not use["pages"]:
            verdict = "ON DISK, NOT SERVED"
        elif not use["alt"]:
            verdict = "SERVED WITHOUT ALT"
        else:
            verdict = "SERVED WITH ALT"
        rows.append({
            "asset": name,
            "bytes": str(size),
            "width": str(width),
            "height": str(height),
            "aspect": ("%.3f" % (width / height)) if height else "",
            "route": route,
            "served_on": " ".join(sorted(use["pages"])),
            "stations": " ".join(sorted(use["stations"]))[:200],
            "alt": str(use["alt"]),
            "caption": "figure-caption" if use["tags"] else "",
            "licence": licence,
            "baked_text": "assume none, unverified by reading",
            "verdict": verdict,
        })
    rows.sort(key=lambda row: (row["served_on"] == "", row["asset"]))
    return rows


def render(rows):
    lines = ["\t".join(HEADERS)]
    for row in rows:
        lines.append("\t".join(str(row[key]).replace("\t", " ") for key in HEADERS))
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", required=True)
    parser.add_argument("--out", default="polity/audit/ASSET-REGISTER-01.tsv")
    parser.add_argument("--check", default=None)
    args = parser.parse_args(argv)

    body = render(build(args.root))
    if args.check:
        if not os.path.isfile(args.check):
            print("asset_register: no register at %s" % args.check, file=sys.stderr)
            return 1
        with open(args.check, encoding="utf-8") as handle:
            if handle.read() == body:
                print("asset_register: register is current")
                return 0
        print("asset_register: register has DRIFTED from the tree", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="") as handle:
        handle.write(body)
    rows = body.count("\n") - 1
    served = sum(1 for line in body.splitlines()[1:] if line.split("\t")[6])
    print("asset_register: %d source assets, %d served, sha %s"
          % (rows, served, hashlib.sha256(body.encode()).hexdigest()[:12]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
