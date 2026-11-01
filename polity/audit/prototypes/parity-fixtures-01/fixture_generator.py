#!/usr/bin/env python3
"""Deterministic miniature generator for the Option B parity fixtures.

This is an auditor prototype. It is not tools/build_capstone.py and it does
not write production pages. It reads the four fixture registers and writes
four small generated HTML files using the machine hooks specified in
README.md.
"""

import argparse
import csv
import html
import os
import sys

REGISTER_FILES = {
    "office": ("office.tsv", "30a-office-cards.html", "Fixture office cards"),
    "articles": ("articles.tsv", "30b-article-index.html", "Fixture article index"),
    "amendments": (
        "amendments.tsv",
        "30c-amendments-register.html",
        "Fixture amendments register",
    ),
    "doctrines": (
        "doctrines.tsv",
        "30d-doctrines-index.html",
        "Fixture doctrines index",
    ),
}

CONTROL_FIELDS = {"generation_status", "exclusion_reason"}


def load_register(path):
    with open(path, encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if reader.fieldnames is None or "source_row_id" not in reader.fieldnames:
            raise ValueError(f"{path}: source_row_id column is required")
        if "generation_status" not in reader.fieldnames:
            raise ValueError(f"{path}: generation_status column is required")
        if "teaching_station_ids" not in reader.fieldnames:
            raise ValueError(f"{path}: teaching_station_ids column is required")
        return reader.fieldnames, list(reader)


def render_register(register_name, title, fieldnames, rows):
    visible_fields = [name for name in fieldnames if name not in CONTROL_FIELDS]
    lines = [
        "<!doctype html>",
        '<html lang="en">',
        f'<head><meta charset="utf-8"><title>{html.escape(title)}</title></head>',
        "<body>",
        f'<table data-parity-register="{html.escape(register_name, quote=True)}">',
        "<thead><tr>"
        + "".join(f"<th>{html.escape(name)}</th>" for name in visible_fields)
        + "</tr></thead>",
        "<tbody>",
    ]
    for row in rows:
        if row.get("generation_status") != "included":
            continue
        source_id = row.get("source_row_id", "")
        station_ids = row.get("teaching_station_ids", "")
        cells = []
        for field in visible_fields:
            value = row.get(field) or ""
            cells.append(
                f'<td data-field="{html.escape(field, quote=True)}">'
                f"{html.escape(value)}</td>"
            )
        lines.append(
            f'<tr data-source-row-id="{html.escape(source_id, quote=True)}" '
            f'data-station-ids="{html.escape(station_ids, quote=True)}">'
            + "".join(cells)
            + "</tr>"
        )
    lines.extend(["</tbody>", "</table>", "</body>", "</html>", ""])
    return "\n".join(lines)


def generate(register_dir, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    written = []
    for register_name, (register_file, output_file, title) in REGISTER_FILES.items():
        register_path = os.path.join(register_dir, register_file)
        fieldnames, rows = load_register(register_path)
        output_path = os.path.join(output_dir, output_file)
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(render_register(register_name, title, fieldnames, rows))
        written.append(output_path)
    return written


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registers", required=True, help="fixture register directory")
    parser.add_argument("--out", required=True, help="generated fixture output directory")
    args = parser.parse_args(argv)
    try:
        written = generate(args.registers, args.out)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"fixture_generator.py: {exc}")
        return 2
    for path in written:
        print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
