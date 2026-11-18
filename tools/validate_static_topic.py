#!/usr/bin/env python3
"""Structural validator for a static topic page.

This checks machine-verifiable constraints only. It does not verify facts,
teaching quality, accessibility, print rendering or release acceptance.
"""

from __future__ import annotations

import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

import yaml


class StructureParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tags: list[tuple[str, dict[str, str]]] = []
        self.text_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.tags.append((tag.lower(), {k.lower(): (v or "") for k, v in attrs}))

    def handle_data(self, data: str) -> None:
        self.text_parts.append(data)


def load_claim_ids(packet_path: Path) -> set[str]:
    data = yaml.safe_load(packet_path.read_text(encoding="utf-8"))
    return {str(packet["claim_id"]) for packet in data.get("packets", [])}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("html", type=Path)
    parser.add_argument(
        "--packet",
        type=Path,
        default=Path("work/topics/history-1858/evidence/evidence-packet.yaml"),
    )
    args = parser.parse_args()

    html_path: Path = args.html
    text = html_path.read_text(encoding="utf-8")
    parsed = StructureParser()
    parsed.feed(text)

    failures: list[str] = []
    notes: list[str] = []

    em = text.count("\u2014")
    en = text.count("\u2013")
    if em or en:
        failures.append(f"dash invariant: em={em} en={en}")
    else:
        notes.append("dash invariant: PASS (0, 0)")

    if "<!doctype html" not in text[:200].lower():
        failures.append("missing HTML5 doctype")
    if not re.search(r"<html\b[^>]*\blang=", text, re.I):
        failures.append("html element missing lang")
    if not re.search(r"<meta\b[^>]*charset=", text, re.I):
        failures.append("missing charset meta")

    if re.search(r"<script\b", text, re.I):
        failures.append("script tag present")
    if re.search(r"\son[a-z]+\s*=", text, re.I):
        failures.append("inline event handler present")
    if re.search(r"javascript\s*:", text, re.I):
        failures.append("javascript URL present")
    if re.search(r"<link\b", text, re.I):
        failures.append("external link tag present")
    if re.search(r"@import\b", text, re.I):
        failures.append("CSS import present")
    if re.search(r"<iframe\b|<object\b|<embed\b", text, re.I):
        failures.append("embedded external content present")

    for tag, attrs in parsed.tags:
        for name in ("src", "href"):
            value = attrs.get(name, "").strip()
            if value and not value.startswith(("#", "/", "./", "../", "mailto:")):
                if name == "src":
                    failures.append(f"external {name}: {value[:80]}")
                elif value.startswith(("http://", "https://", "//")):
                    failures.append(f"external {name}: {value[:80]}")

    if "@media print" not in text:
        failures.append("missing @media print")

    svg_count = sum(1 for tag, _ in parsed.tags if tag == "svg")
    twin_count = len(re.findall(r'class="[^"]*\bvisual-twin\b', text))
    sr_only_count = len(re.findall(r'class="[^"]*\bsr-only\b', text))
    if svg_count == 0:
        failures.append("no SVG present")
    if twin_count < svg_count:
        failures.append(f"twin count {twin_count} < svg count {svg_count}")
    if sr_only_count < 1:
        failures.append("no sr-only class found")

    title_ids: list[str] = []
    desc_ids: list[str] = []
    viewboxes = 0
    labelled_by: list[str] = []
    for tag, attrs in parsed.tags:
        if tag == "svg":
            if attrs.get("viewbox"):
                viewboxes += 1
            if attrs.get("aria-labelledby"):
                labelled_by.append(attrs["aria-labelledby"])
        if tag == "title" and attrs.get("id"):
            title_ids.append(attrs["id"])
        if tag == "desc" and attrs.get("id"):
            desc_ids.append(attrs["id"])
    if viewboxes != svg_count:
        failures.append(f"viewBox count {viewboxes} != svg count {svg_count}")
    if len(title_ids) < svg_count:
        failures.append("SVG title id missing")
    if len(desc_ids) < svg_count:
        failures.append("SVG desc id missing")
    if len(set(title_ids)) != len(title_ids):
        failures.append("duplicate SVG title id")
    if len(set(desc_ids)) != len(desc_ids):
        failures.append("duplicate SVG desc id")
    for ref in labelled_by:
        for ident in ref.split():
            if ident not in title_ids + desc_ids:
                failures.append(f"aria-labelledby target missing: {ident}")

    claim_ids = load_claim_ids(args.packet)
    used = set(re.findall(r'data-claim="([^"]+)"', text))
    referenced: set[str] = set()
    for value in used:
        referenced.update(value.split())
    unknown = sorted(referenced - claim_ids)
    if unknown:
        failures.append("unknown claim IDs: " + ", ".join(unknown))
    else:
        notes.append(f"claim IDs: PASS ({len(referenced)} known IDs)")
    if not referenced:
        failures.append("no data-claim references found")

    if "visual-twin" in text:
        between = re.search(r"</svg>(.{0,1200}?)visual-twin", text, re.S)
        if not between:
            failures.append("visual twin is not adjacent to the SVG")

    if failures:
        print("STRUCTURAL_RESULT: FAIL")
        for item in failures:
            print("FAIL " + item)
        for item in notes:
            print("NOTE " + item)
        return 1

    print("STRUCTURAL_RESULT: PASS")
    for item in notes:
        print("PASS " + item)
    print("PASS valid HTML structure and doctype")
    print("PASS no script, handler, JS URL, link or external asset")
    print("PASS @media print present")
    print(f"PASS SVG count {svg_count}; twin count {twin_count}; sr-only count {sr_only_count}")
    print(f"PASS claim references {len(referenced)} of {len(claim_ids)} packet IDs")
    print("LIMITS machine checks only; facts, teaching, screen reader, visual meaning and print proof are not tested")
    return 0


if __name__ == "__main__":
    sys.exit(main())
