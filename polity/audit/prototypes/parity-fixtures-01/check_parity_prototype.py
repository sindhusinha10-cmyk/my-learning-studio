#!/usr/bin/env python3
"""Reference parity checker for the Option B auditor fixtures.

This prototype defines the test behaviour expected from the production
tools/check_parity.py. It is not the production checker. It compares one
canonical TSV register with one generated HTML file using these hooks:

* each generated body row carries data-source-row-id;
* each generated body row carries data-station-ids;
* each compared value sits in a cell with data-field equal to the TSV
  column name.

Exit codes: 0 pass, 1 parity failure, 2 input or schema error.
"""

import argparse
import csv
import glob
import hashlib
import html
import os
import re
import sys
from collections import Counter
from html.parser import HTMLParser

CONTROL_FIELDS = {"generation_status", "exclusion_reason"}


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def normalise(value):
    return " ".join(html.unescape(value or "").split())


def station_set(value):
    return {
        item.strip()
        for item in re.split(r"[;,]", value or "")
        if item.strip()
    }


class GeneratedTableParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_tbody = False
        self.current_row = None
        self.current_field = None
        self.current_text = []
        self.rows = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "tbody":
            self.in_tbody = True
        elif tag == "tr" and self.in_tbody:
            self.current_row = {
                "source_row_id": values.get("data-source-row-id", ""),
                "station_ids": values.get("data-station-ids", ""),
                "fields": {},
                "duplicate_fields": [],
            }
        elif tag in {"td", "th"} and self.current_row is not None:
            self.current_field = values.get("data-field", "")
            self.current_text = []

    def handle_data(self, data):
        if self.current_row is not None and self.current_field is not None:
            self.current_text.append(data)

    def handle_endtag(self, tag):
        if tag in {"td", "th"} and self.current_row is not None:
            if self.current_field:
                value = normalise("".join(self.current_text))
                if self.current_field in self.current_row["fields"]:
                    self.current_row["duplicate_fields"].append(self.current_field)
                else:
                    self.current_row["fields"][self.current_field] = value
            self.current_field = None
            self.current_text = []
        elif tag == "tr" and self.current_row is not None:
            self.rows.append(self.current_row)
            self.current_row = None
        elif tag == "tbody":
            self.in_tbody = False


def load_register(path):
    with open(path, encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        fieldnames = reader.fieldnames or []
        required = {"source_row_id", "generation_status", "teaching_station_ids"}
        missing = required.difference(fieldnames)
        if missing:
            raise ValueError(
                f"{path}: missing required column(s): {', '.join(sorted(missing))}"
            )
        rows = []
        for row in reader:
            rows.append({key: normalise(value) for key, value in row.items()})
        return fieldnames, rows


def station_ids_in_tree(book_src):
    ids = set()
    for path in glob.glob(os.path.join(book_src, "**", "*.html"), recursive=True):
        with open(path, encoding="utf-8") as handle:
            ids.update(re.findall(r'\bid="([^"]+)"', handle.read()))
    return ids


def check(register_path, generated_path, book_src, generator_path):
    failures = []

    def fail(code, detail):
        failures.append((code, detail))

    fieldnames, register_rows = load_register(register_path)
    visible_fields = [name for name in fieldnames if name not in CONTROL_FIELDS]

    register_counts = Counter(row["source_row_id"] for row in register_rows)
    for source_id, count in sorted(register_counts.items()):
        if not source_id:
            fail("MISSING_SOURCE_ID", "canonical register contains a blank source_row_id")
        elif count > 1:
            fail(
                "DUPLICATE_SOURCE_ID",
                f"canonical source_row_id {source_id} occurs {count} times",
            )

    included = {}
    excluded = {}
    for row in register_rows:
        source_id = row["source_row_id"]
        status = row.get("generation_status", "")
        if status == "included":
            included[source_id] = row
            if not station_set(row.get("teaching_station_ids", "")):
                fail("MISSING_STATION", f"{source_id}: no teaching_station_ids")
        elif status == "excluded":
            excluded[source_id] = row
            if not row.get("exclusion_reason"):
                fail(
                    "EXCLUSION_WITHOUT_REASON",
                    f"{source_id}: excluded without exclusion_reason",
                )
        else:
            fail(
                "UNKNOWN_GENERATION_STATUS",
                f"{source_id}: generation_status is {status!r}",
            )

    with open(generated_path, encoding="utf-8") as handle:
        parser = GeneratedTableParser()
        parser.feed(handle.read())
    generated_rows = parser.rows

    generated_counts = Counter(
        row["source_row_id"] for row in generated_rows if row["source_row_id"]
    )
    for index, row in enumerate(generated_rows, start=1):
        source_id = row["source_row_id"]
        if not source_id:
            fail("MISSING_SOURCE_ID", f"generated body row {index} has no source_row_id")
            continue
        if generated_counts[source_id] > 1 and row is not next(
            item for item in generated_rows if item["source_row_id"] == source_id
        ):
            fail(
                "DUPLICATE_GENERATED_ROW",
                f"generated source_row_id {source_id} occurs more than once",
            )
        for field in row["duplicate_fields"]:
            fail(
                "DUPLICATE_FIELD",
                f"{source_id}: data-field {field} occurs more than once",
            )
        if source_id in excluded:
            fail(
                "EXCLUDED_ROW_GENERATED",
                f"{source_id}: excluded canonical row was generated",
            )
            continue
        canonical = included.get(source_id)
        if canonical is None:
            fail(
                "ORPHAN_GENERATED_ROW",
                f"{source_id}: no included canonical row has this source_row_id",
            )
            continue
        for field in visible_fields:
            if field == "teaching_station_ids":
                continue
            expected = normalise(canonical.get(field, ""))
            if field not in row["fields"]:
                fail("MISSING_FIELD", f"{source_id}: generated field {field} is absent")
            elif row["fields"][field] != expected:
                fail(
                    "FIELD_MISMATCH",
                    f"{source_id}: {field} generated {row['fields'][field]!r}, "
                    f"canonical {expected!r}",
                )
        if "teaching_station_ids" not in row["fields"]:
            fail(
                "MISSING_FIELD",
                f"{source_id}: generated field teaching_station_ids is absent",
            )
        expected_stations = station_set(canonical.get("teaching_station_ids", ""))
        generated_hook_stations = station_set(row.get("station_ids", ""))
        generated_cell_stations = station_set(
            row["fields"].get("teaching_station_ids", "")
        )
        station_cell_present = "teaching_station_ids" in row["fields"]
        if generated_hook_stations != expected_stations or (
            station_cell_present and generated_cell_stations != expected_stations
        ):
            fail(
                "FIELD_MISMATCH",
                f"{source_id}: teaching_station_ids hook "
                f"{sorted(generated_hook_stations)!r}, cell "
                f"{sorted(generated_cell_stations)!r}, canonical "
                f"{sorted(expected_stations)!r}",
            )

    generated_ids = {row["source_row_id"] for row in generated_rows if row["source_row_id"]}
    for source_id in sorted(set(included).difference(generated_ids)):
        fail("MISSING_GENERATED_ROW", f"{source_id}: included row was not generated")

    valid_stations = station_ids_in_tree(book_src)
    checked_stations = set()
    for row in generated_rows:
        source_id = row["source_row_id"] or "<missing source id>"
        for station_id in sorted(station_set(row.get("station_ids", ""))):
            checked_stations.add(station_id)
            if station_id not in valid_stations:
                fail(
                    "UNRESOLVED_STATION",
                    f"{source_id}: station id {station_id} does not resolve in {book_src}",
                )

    print(f"register={register_path}")
    print(f"register_sha256={sha256_file(register_path)}")
    print(f"generated={generated_path}")
    print(f"generated_sha256={sha256_file(generated_path)}")
    print(f"generator={generator_path}")
    print(f"generator_sha256={sha256_file(generator_path)}")
    print(
        "counts: "
        f"canonical={len(register_rows)} included={len(included)} "
        f"excluded={len(excluded)} generated={len(generated_rows)} "
        f"stations_checked={len(checked_stations)}"
    )
    for code, detail in failures:
        print(f"PARITY FAILURE [{code}] {detail}")
    if failures:
        print(f"check_parity_prototype.py: {len(failures)} failure(s), exit 1")
        return 1
    print("check_parity_prototype.py: 0 failures, exit 0")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--register", required=True)
    parser.add_argument("--generated", required=True)
    parser.add_argument("--book-src", required=True)
    parser.add_argument("--generator", required=True)
    args = parser.parse_args(argv)
    try:
        return check(args.register, args.generated, args.book_src, args.generator)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"check_parity_prototype.py: {exc}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
